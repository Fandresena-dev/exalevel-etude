import json
import re
import polars as pl
from sqlalchemy.orm import Session
from collections import defaultdict
from typing import Tuple, List, Dict, Optional, Any
from sqlalchemy import func, and_
from app.logic.billing_manual.models import BillingManual
import app.logic.billing_manual.services as services

# -----------------------------
# Champs requis
# -----------------------------
# Champs requis dans le JSON event_detail (snake_case)
EVENT_DETAIL_REQUIRED = [
    "scheme", "type", "category", "fee_type",
    "product_sub_type", "product", "product_type",
    "factor", "billing_frequency", "region", "geography",
    # ajoute si utilisés par ta règle:
    "code_category", "service_code"
]

# Champs requis au niveau top-level SQL (colonnes)
TOPLEVEL_REQUIRED = ["event_id", "country"]

# -----------------------------
# Normalisation de clés
# -----------------------------
# alias explicites -> clé canonique
SNAKE_CASE_MAP = {
    "Code category": "code_category",
    "code category": "code_category",
    "Factor": "factor",
    # ajoute d’autres alias ici si tu en croises
}

def to_snake(name: str) -> str:
    """'Code category' -> 'code_category', 'Product-Type' -> 'product_type'"""
    s = name.strip()
    s = s.replace("/", " ").replace("-", " ")
    s = re.sub(r"\s+", "_", s)
    s = re.sub(r"[^0-9a-zA-Z_]+", "", s)
    return s.lower()

def is_missing_value(v) -> bool:
    if v is None:
        return True
    if isinstance(v, str):
        return v.strip() == ""
    if isinstance(v, (list, dict)):
        return len(v) == 0
    return False

def normalize_keys_to_snake(d: dict) -> dict:
    if not isinstance(d, dict):
        return {}
    out = {}
    for k, v in d.items():
        nk = SNAKE_CASE_MAP.get(k, to_snake(k))
        # si la clé existe déjà, conserve une valeur non-vide si possible
        if nk not in out or is_missing_value(out[nk]):
            out[nk] = v
    return out

# -----------------------------
# Filtres (utilisent JSON normalisé)
# -----------------------------
def filter_billing_data(df: pl.DataFrame,
                        manual_id: str = None,
                        event_id: str = None,
                        scheme: str = None,
                        country: str = None,
                        product: str = None,
                        product_type: str = None,
                        type: str = None,
                        fee_type: str = None,
                        factor: str = None,
                        frequency: str = None,
                        region: str = None,
                        geography: str = None) -> pl.DataFrame:

    filters = []

    if manual_id:
        try:
            filters.append(pl.col("id") == int(manual_id))
        except ValueError:
            return df.head(0)

    if event_id:
        filters.append(pl.col("event_id").cast(pl.Utf8).str.to_lowercase() == event_id.lower())

    criteria = [
        ("scheme", scheme),
        ("country", country),  # NB: top-level, mais conservé pour compat descendante
        ("product", product),
        ("product_type", product_type),
        ("type", type),
        ("fee_type", fee_type),
        ("factor", factor),
        ("billing_frequency", frequency),
        ("region", region),
        ("geography", geography),
    ]

    for key, value in criteria:
        if value:
            # Les clés du JSON sont désormais normalisées (snake_case)
            filters.append(
                pl.col("event_detail")
                  .cast(pl.Utf8, strict=False)
                  .str.json_path_match(f"$.{key}")
                  .str.to_lowercase() == value.lower()
            )

    if not filters:
        return df

    combined = filters[0]
    for f in filters[1:]:
        combined &= f
    return df.filter(combined)

# -----------------------------
# API principale de filtrage
# -----------------------------
def get_filtered_billing_data(session: Session,
                              manual_id: Optional[str] = None,
                              event_id: Optional[str] = None,
                              scheme: Optional[str] = None,
                              country_code: Optional[str] = None,  # code pays ex: "MG"
                              product: Optional[str] = None,
                              product_type: Optional[str] = None,
                              type: Optional[str] = None,
                              fee_type: Optional[str] = None,
                              factor: Optional[str] = None,
                              frequency: Optional[str] = None,
                              region: Optional[str] = None,
                              geography: Optional[str] = None,
                              status: str = "all",     # "all" | "incomplete" | "completed"
                              page: int = 1,
                              page_size: int = 20) -> Dict[str, Any]:

    # 1) Charger uniquement les colonnes utiles
    cols = (
        session.query(
            BillingManual.id,
            BillingManual.event_id,
            BillingManual.country,        # top-level code pays en base ("MG", "MU", ...)
            BillingManual.event_detail
        )
    ).all()

    if not cols:
        return {"total": 0, "page": page, "page_size": page_size, "items": []}

    # 2) Construire DataFrame Polars (en normalisant le JSON)
    rows = []
    for rid, ev_id, country_db, detail in cols:
        try:
            ed = detail if isinstance(detail, dict) else {}
        except Exception:
            ed = {}
        ed_norm = normalize_keys_to_snake(ed)
        detail_str = json.dumps(ed_norm)
        rows.append({
            "id": rid,
            "event_id": ev_id or "",
            "country": country_db or "",      # contient le code pays top-level
            "event_detail": detail_str,
        })

    df = pl.DataFrame(rows)

    # 3) Pré-filtre par country_code sur la colonne TOP-LEVEL (code pays)
    if country_code:
        df = df.filter(pl.col("country").str.to_uppercase() == country_code.upper())

    # 4) Filtres "métier" (event_detail JSON + autres champs)
    filtered_df = filter_billing_data(
        df,
        manual_id=manual_id,
        event_id=event_id,
        scheme=scheme,
        product=product,
        product_type=product_type,
        type=type,
        fee_type=fee_type,
        factor=factor,
        frequency=frequency,
        region=region,
        geography=geography
    )

    # 5) Calcul du statut par ligne (annotation) puis éventuel filtrage par status
    #    - Si un country_code est donné: on calcule les IDs manquants pour ce pays
    #    - Sinon: on calcule globalement (tous pays)
    if country_code:
        missing_ids = set(get_missing_ids(session, country_code, scheme))
    else:
        # global fallback: tous les IDs incomplets (tous pays confondus)
        _, rows_with_missing = missing_summary(scheme, session)
        missing_ids = set(row["id"] for row in rows_with_missing)

    # Annoter chaque ligne
    filtered_df = filtered_df.with_columns([
        pl.col("id").is_in(list(missing_ids)).alias("is_incomplete"),
        pl.when(pl.col("id").is_in(list(missing_ids)))
          .then(pl.lit("incomplete"))
          .otherwise(pl.lit("completed"))
          .alias("status")
    ])

    # Si on a demandé un status précis, filtrer dessus
    if status in ("incomplete", "completed"):
        filtered_df = filtered_df.filter(pl.col("status") == status)

    # 6) Total avant pagination
    total = filtered_df.height

    # 7) Pagination
    page = max(1, int(page))
    page_size = max(1, int(page_size))
    offset = (page - 1) * page_size
    paginated_df = filtered_df.slice(offset, page_size)

    # 8) Sortie
    items = paginated_df.fill_null("").to_dicts()
    for row in items:
        try:
            row["event_detail"] = json.loads(row.get("event_detail") or "{}")
            code = (row.get("country") or "").strip().upper()
            name = services.get_country_name(code) or code
            row["country"] = name   
        except (json.JSONDecodeError, TypeError):
            row["event_detail"] = None

    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "items": items
    }

# -----------------------------
# Détection des champs manquants
# -----------------------------
def find_missing_fields(df: pl.DataFrame) -> tuple[dict, list]:
    missing_counts = defaultdict(int)
    rows_with_missing = []

    for row in df.iter_rows(named=True):
        row_id   = row.get("id")
        country  = row.get("country") or ""
        event_id = row.get("event_id") or ""
        raw_json = row.get("event_detail")

        # 1) parse JSON
        try:
            detail_dict = json.loads(raw_json) if isinstance(raw_json, str) else {}
        except json.JSONDecodeError:
            detail_dict = {}

        # 2) normalise les CLÉS en snake_case (alias inclus)
        normalized_detail = normalize_keys_to_snake(detail_dict)

        # 3) manquants TOP-LEVEL
        top_missing = []
        if not (event_id and str(event_id).strip()):
            top_missing.append("event_id")
        if not (country and str(country).strip()):
            top_missing.append("country")

        # 4) manquants dans event_detail
        detail_missing = [
            f for f in EVENT_DETAIL_REQUIRED
            if f not in normalized_detail or is_missing_value(normalized_detail.get(f))
        ]

        missing_fields = top_missing + detail_missing

        for f in missing_fields:
            missing_counts[f] += 1

        if missing_fields:
            rows_with_missing.append({
                "id": row_id,
                "country": country,
                "event_id": event_id,
                "missing_fields": missing_fields
            })

    return dict(missing_counts), rows_with_missing

def missing_summary(scheme: str, session: Session) -> tuple[dict, list]:
    # results = session.query(BillingManual).all()
    results = (session.query(BillingManual).filter(BillingManual.event_detail["scheme"].astext == scheme).all())
    rows = []
    for row in results:
        try:
            ed = row.event_detail if isinstance(row.event_detail, dict) else {}
        except Exception:
            ed = {}
        ed_norm = normalize_keys_to_snake(ed)
        detail = json.dumps(ed_norm)

        rows.append({
            "id": row.id,
            "event_id": row.event_id,
            "country": row.country,
            "event_detail": detail
        })

    df = pl.DataFrame(rows)
    return find_missing_fields(df)

def filter_missing_by_country(rows_with_missing: list[dict], country_code: str) -> pl.DataFrame:
    df = pl.DataFrame(rows_with_missing)
    return df.filter(pl.col("country").str.to_uppercase() == country_code.upper())

def get_missing_ids(session: Session, country_code: str, scheme: str) -> List[int]:
    """
    IDs 'incomplete' pour un pays (country_code attendu, ex: 'MG').
    """
    _, rows_with_missing = missing_summary(scheme, session)  # list[dict]
    df = filter_missing_by_country(rows_with_missing, country_code)
    return [row["id"] for row in df.to_dicts()]

# -----------------------------
# Récap des lignes complètes (SQL)
# -----------------------------
def _jsonb_non_empty(jsonb_col, key: str):
    # Vérifie que event_detail->>key est non vide
    return func.coalesce(jsonb_col[key].astext, "") != ""

def complete_summary(session: Session) -> Tuple[Dict, List[Dict]]:
    """
    Renvoie:
      - complete_counts: {"total_complete": n, "by_country": {CC: n}}
      - rows_with_complete: [{"id": int, "country": str, "event_id": str}]
    Critère: toutes les clés EVENT_DETAIL_REQUIRED présentes et non vides dans event_detail (JSONB),
             ET champs top-level non vides (event_id, country).
    """
    # 1) clause "complet" JSON
    json_clauses = [_jsonb_non_empty(BillingManual.event_detail, f) for f in EVENT_DETAIL_REQUIRED]

    # 2) clause top-level
    tl_event_id_ok = func.coalesce(func.trim(BillingManual.event_id), "") != ""
    tl_country_ok  = func.coalesce(func.trim(BillingManual.country), "") != ""

    is_complete = and_(*(json_clauses + [tl_event_id_ok, tl_country_ok]))

    # 3) Lignes complètes (id, country, event_id)
    rows = (
        session.query(
            BillingManual.id,
            BillingManual.country,
            BillingManual.event_id,
        )
        .filter(is_complete)
        .all()
    )

    rows_with_complete = [
        {
            "id": rid,
            "country": (country or "").upper(),
            "event_id": event_id,
        }
        for (rid, country, event_id) in rows
    ]

    # 4) Comptage par pays
    by_country_rows = (
        session.query(
            func.upper(BillingManual.country),
            func.count(BillingManual.id)
        )
        .filter(is_complete)
        .group_by(func.upper(BillingManual.country))
        .all()
    )
    complete_counts = {
        "total_complete": len(rows_with_complete),
        "by_country": {cc or "": cnt for cc, cnt in by_country_rows},
    }
    return complete_counts, rows_with_complete

def get_complete_ids(session: Session, country_code: str) -> List[int]:
    """
    IDs 'completed' pour un pays (country_code attendu, ex: 'MG').
    """
    _, rows_with_complete = complete_summary(session)  # list[dict] [{"id","country","event_id"}]
    cc = (country_code or "").upper()
    return [r["id"] for r in rows_with_complete if (r.get("country") or "").upper() == cc]
