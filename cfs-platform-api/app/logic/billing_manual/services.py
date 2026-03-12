import csv, io
import polars as pl
from datetime import datetime
from fastapi import HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import distinct, func
from app.logic.billing_manual.models import BillingManual, BillingManualChange
from app.logic.billing_invoice.models import FileMetadata
from app.util.country_catalog import CountryCatalog
import app.logic.billing_manual.category as category
from typing import Iterable, Tuple, Optional, List, Dict

CsvResult = Tuple[Optional[str], Optional[io.StringIO]]
country_catalog = CountryCatalog.default()

HEADERS = [
    "event_id", "scheme", "country", "type", "category", "fee_type",
    "product_sub_type", "product", "product_type", "factor",
    "billing_frequency", "region", "geography"
]

def get_country_code(country_name: str) -> str:
    if not country_name:
        raise ValueError("Nom de pays manquant")
    c = country_catalog.lookup(country_name)  # -> dict | None
    if not c:
        raise ValueError(f"Pays inconnu : {country_name}")
    return c.get("alpha2")  # JSON = "alpha2"

def get_country_name(code: str) -> str | None:
    if not code:
        return None
    c = country_catalog.get_by_alpha2(code)  # -> dict | None
    if not c:
        return None
    # priorité au "name", fallback sur "official_name"
    return c.get("name") or c.get("official_name")

def get_distinct_existing_country(session: Session) -> dict[str, str]:
    results = session.query(distinct(BillingManual.country)).all()
    country_codes = [str(row[0]).strip().upper() for row in results if row[0]]

    country_map: dict[str, str] = {}
    for code in country_codes:
        name = get_country_name(code)
        if name:  # n'ajoute pas si None
            country_map[code] = name
        else:
            print(f"[WARN] Code pays inconnu ou sans nom: {code!r}")
    return country_map

def insert_billing_manual(db: Session, billing_data: dict, keyS3:str, user:str):

    # Évite de retraiter un fichier déjà ingéré
    if db.query(FileMetadata).filter(FileMetadata.path == keyS3).first():
        print(f"File already processed: {keyS3}")
        return

    # Création de FileMetadata
    file_meta = FileMetadata(
        filename=keyS3.split("/")[-1],
        path=keyS3,
        source=user,
        uploaded_at=datetime.utcnow(),
        processed="yes"
    )
    db.add(file_meta)
    db.flush()

    for event_key, event_detail in billing_data.items():
        event_id = event_detail.get("event_id", event_key)
        country_name = event_detail.get("country", "")
        country_code = get_country_code(country_name)

        event = BillingManual(
            country=country_code,
            event_id=event_id,
            file_metadata_id=file_meta.id,
            event_detail=event_detail
        )
        db.add(event)

    db.commit()

def update_event_detail(manual_id: int, updates: Dict[str, str], modified_by: str, db: Session):
    bm = db.query(BillingManual).filter(BillingManual.id == manual_id).first()
    if not bm:
        raise HTTPException(status_code=404, detail="Manual ID not found")

    detail = bm.event_detail or {}
    detail = {k.lower(): v for k, v in detail.items()}

    updated_fields = {}

    for k, v in updates.items():
        key_lower = k.lower()
        old_value = detail.get(key_lower)
        if old_value != v:
            detail[key_lower] = v
            updated_fields[key_lower] = {"old": old_value, "new": v}

    if updated_fields:
        bm.event_detail = detail
        db.add(BillingManualChange(
            manual_id=manual_id,
            event_id=bm.event_id,
            modified_fields=updated_fields,
            modified_by=modified_by,
            modified_at=datetime.utcnow()
        ))
        db.commit()

    return {
        "manual_id": manual_id,
        "event_id": bm.event_id,
        "modified_fields": updated_fields,
        "modified_by": modified_by
    }

def get_categorized_fee(db: Session):
    manuals = db.query(BillingManual).all()
    mapping = category.get_fee_category()

    results = []
    for m in manuals:
        result = category.categorize_fee(m.event_detail, mapping)
        results.append({
            "event_id": m.event_id,
            "country": m.country,
            "fee_category": result["category"],
            "category_source": result["source"]
        })

    return results

def get_number_event_id(db:Session):
    return db.query(BillingManual).count()

def get_nb_pending_event_id(rows_with_missing: list[dict], country_code: str) -> int:
    return sum(1 for row in rows_with_missing if row["country"] == country_code)

def get_nb_completed_event_id(db: Session, rows_with_missing: list[dict], country_code: str, scheme: str) -> int:
    all_event_ids = {
        eid for (eid,) in db.query(BillingManual.event_id)
        .filter(BillingManual.country == country_code, BillingManual.event_detail["scheme"].astext == scheme)
        .distinct()
        .all()
    }

    pending_ids = {
        row["event_id"] for row in rows_with_missing
        if row["country"] == country_code
    }

    return len(all_event_ids - pending_ids)

def apply_csv_updates(file_path: str, modified_by: str, db: Session):
    """
    Applique les mises à jour à partir d’un CSV :
    - utilise event_id,
    - transforme le pays avec get_country_code,
    - ignore les champs vides,
    - historise les modifications.
    """
    df = pl.read_csv(file_path)
    update_logs = []
    update_count = 0
    insert_count = 0

    for row in df.iter_rows(named=True):
        event_id = row.get("event_id")
        raw_country = row.get("country")
        if not event_id or not raw_country:
            continue

        country_code = get_country_code(str(raw_country))

        manual = db.query(BillingManual).filter_by(event_id=event_id, country=country_code).first()

        updates = {
            k: v
            for k, v in row.items()
            if k.lower() not in ("event_id", "country") and str(v).strip().lower() not in ("", "none", "null")
        }

        if manual:
            if updates:
                result = update_event_detail(manual.id, updates, modified_by, db)
                if result["modified_fields"]:
                    update_logs.append(result)
                    update_count += 1
        else:
            new_event_detail = updates
            # 1. On tente de récupérer un file_metadata_id existant pour ce event_id
            reference_manual = db.query(BillingManual).filter_by(event_id=event_id).first()
            if reference_manual:
                file_metadata_id = reference_manual.file_metadata_id
            else:
                # Sinon, fallback vers un FileMetadata par défaut
                default_meta = db.query(FileMetadata).filter_by(path="manual_import").first()
                if not default_meta:
                    default_meta = FileMetadata(
                        filename="manual_import.csv",
                        path="manual_import",
                        source=modified_by,
                        uploaded_at=datetime.utcnow(),
                        processed="yes"
                    )
                    db.add(default_meta)
                    db.flush()
                file_metadata_id = default_meta.id

            # Ensuite, on insère
            new_manual = BillingManual(
                event_id=event_id,
                country=country_code,
                event_detail=new_event_detail,
                file_metadata_id=file_metadata_id
            )
            db.add(new_manual)
            db.flush()

            db.add(BillingManualChange(
                manual_id=new_manual.id,
                event_id=event_id,
                modified_fields={"created": new_event_detail},
                modified_by=modified_by,
                modified_at=datetime.utcnow()
            ))
            update_logs.append({
                "manual_id": new_manual.id,
                "event_id": event_id,
                "modified_fields": {"created": new_event_detail},
                "modified_by": modified_by
            })
            insert_count += 1

    db.commit()

    return {
        "message": f"{update_count} updated, {insert_count} inserted"
    }

def _write_billing_manual_csv(rows: Iterable[BillingManual], filename_prefix: str, country: str) -> CsvResult:
    rows = list(rows)
    if not rows:
        return None, None
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(HEADERS)

    for row in rows:
        details = row.event_detail or {}
        country_code = getattr(row, "country", "") or ""
        country_name = get_country_name(country_code) if country_code else ""

        writer.writerow([
            getattr(row, "event_id", "") or "",
            details.get("scheme", ""),
            country_name,
            details.get("type", ""),
            details.get("category", ""),
            details.get("fee_type", ""),
            details.get("product_sub_type", ""),
            details.get("product", ""),
            details.get("product_type", ""),
            details.get("factor", ""),
            details.get("billing_frequency", ""),
            details.get("region", ""),
            details.get("geography", ""),
        ])

    filename = f"{filename_prefix}_{country.upper()}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    output.seek(0)
    return filename, output

def generate_missing_billing_csv(
    country: str,
    db: Session,
    rows_with_missing: list[dict]
) -> CsvResult:
    target = country.upper()
    ids_to_export = [
        row["id"]
        for row in rows_with_missing
        if (row.get("country") or "").upper() == target
    ]

    if not ids_to_export:
        return None, None

    rows = db.query(BillingManual).filter(BillingManual.id.in_(ids_to_export)).all()
    return _write_billing_manual_csv(rows, "billing_manual_incomplete", country)

def generate_complete_billing_csv(
    country: str,
    db: Session,
    rows_with_complete: List[Dict],
) -> CsvResult:
    target = country.upper()
    ids_to_export = [r["id"] for r in rows_with_complete if (r.get("country") or "").upper() == target]
    if not ids_to_export:
        return None, None

    rows = db.query(BillingManual).filter(BillingManual.id.in_(ids_to_export)).all()
    return _write_billing_manual_csv(rows, "billing_manual_complete", country)

def generate_both_billing_csv_via_country(
    country: str,
    scheme: str,
    db: Session,
) -> CsvResult:
    """
    Exporter *tous* les enregistrements du pays (plus simple/rapide que fusionner 2 listes).
    """
    rows = (
        db.query(BillingManual)
        .filter(func.upper(BillingManual.country) == country.upper(), BillingManual.event_detail["scheme"].astext == scheme)
        .all()
    )
    return _write_billing_manual_csv(rows, "billing_manual_both", country)