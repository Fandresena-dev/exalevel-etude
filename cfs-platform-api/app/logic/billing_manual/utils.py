from collections import defaultdict, Counter
from typing import Dict, Any, Iterable, List, Set, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import select
import copy
import re
import app.logic.billing_manual.category as category
import app.logic.billing_manual.extractor as extractor
from app.logic.billing_manual.fee_structure import FeeStructure
from app.logic.billing_manual.models import BillingManual

import boto3
import pandas as pd
from io import BytesIO

def get_billing_manual_info(keyS3: str, country_name: str) -> dict:

    aws_access_key="VOTRE_CLE_ICI"
    aws_secret_key="VOTRE_CLE_ICI"
    bucket="cfs-africa"
    key=keyS3

    #path = file_path
    structured_block = {}
    fee = FeeStructure()

    file_info = extractor.extract_scheme_country(
        aws_access_key=aws_access_key,
        aws_secret_key=aws_secret_key,
        bucket=bucket,
        key=key,
        country_name=country_name
    )
    main_country = file_info["Country"]

    blocs_par_code = extractor.extract_billing_manual_block(
        aws_access_key=aws_access_key,
        aws_secret_key=aws_secret_key,
        bucket=bucket,
        key=key
    )

    for code, bloc in blocs_par_code.items():
        event_header = extractor.extract_event_header(bloc)
        fee_category = category.extract_fee_category_info(code, bloc)
        fee_structure = fee.extract_fee_structure(bloc)
        rate_section = extractor.extract_rate_section(bloc,main_country)
        type = extractor.extract_type_from_rates(rate_section, main_country)

        event_dict = {**file_info, **event_header, **fee_category, **type, **fee_structure, **rate_section}
        event_dict = {k: v for k, v in event_dict.items() if v is not None}

        structured_block[code] = event_dict

    return structured_block



def get_billing_manual_info_visa(keyS3: str, country_name: str) -> dict:

    aws_access_key = "VOTRE_CLE_ICI"
    aws_secret_key = "VOTRE_CLE_ICI"
    bucket = "cfs-africa"

    # --- Download file from S3 ---
    s3 = boto3.client(
        "s3",
        aws_access_key_id=aws_access_key,
        aws_secret_access_key=aws_secret_key,
    )

    response = s3.get_object(Bucket=bucket, Key=keyS3)
    file_bytes = response["Body"].read()

    # --- Read Excel ---
    df = pd.read_excel(BytesIO(file_bytes), header=None, engine="openpyxl")

    structured_block = {}

    # --- Extract main header (Row 1–60) ---
    main_header_df = df.iloc[0:60]
    main_header_values = main_header_df.dropna(how="all").values.flatten()

    file_info = {
        "country": country_name,
        "source": "visa_excel",
    }

    # --- Detect repeating header + detail blocks ---
    i = 0
    event_counter = 1

    while i < len(df):

        row = df.iloc[i]

        # Detect start of detail section
        if str(row[0]).strip().lower() == "description":

            # --- Extract header block (above description until blank row) ---
            h_start = i - 1
            while h_start >= 0 and not df.iloc[h_start].isnull().all():
                h_start -= 1

            header_df = df.iloc[h_start+1:i]

            # --- Extract detail block ---
            j = i + 1
            while j < len(df) and not df.iloc[j].isnull().all():
                j += 1

            detail_df = df.iloc[i:j, 0:2]
            detail_df.columns = ["description", "fee_rate"]

            # Clean rows
            detail_df = detail_df.dropna(subset=["description"])

            # --- Convert to list of dict ---
            detail_list = detail_df.to_dict(orient="records")

            # --- Build event dictionary ---
            event_key = f"event_{event_counter}"

            event_dict = {
                **file_info,
                "event_id": event_key,
                "header_raw": header_df.fillna("").values.tolist(),
                "fees": detail_list,
            }

            structured_block[event_key] = event_dict

            event_counter += 1
            i = j

        else:
            i += 1

    return structured_block


def normalize_keys(obj):
    import json

    def fix_key(key):
        return key.lower().replace(" ", "_").replace("-", "_")

    if isinstance(obj, str):
        try:
            parsed = json.loads(obj)
            return normalize_keys(parsed)
        except json.JSONDecodeError:
            return obj
    elif isinstance(obj, dict):
        return {
            fix_key(k): normalize_keys(v)
            for k, v in obj.items()
        }
    elif isinstance(obj, list):
        return [normalize_keys(i) for i in obj]
    else:
        return obj

#Pour completer les informations des events IDs    

from collections import defaultdict
from typing import Dict, Any, Iterable, List, Set, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import select
import copy
import re
import json

# from your_project.models import BillingManual

RATE_KEY_PATTERN = re.compile(r"rate", re.IGNORECASE)
EXCLUDED_KEYS: Set[str] = {"country", "event_id"}

def is_missing(value: Any) -> bool:
    if value is None:
        return True
    if isinstance(value, str):
        return value.strip() == ""
    if isinstance(value, (list, dict)):
        return len(value) == 0
    return False

def key_is_excluded(key: str, event_id: str) -> bool:
    """
    Exclut toujours country et event_id.
    Exclut les champs contenant 'rate' sauf si l'event_id commence par 'T'.
    """
    if key in EXCLUDED_KEYS:
        return True
    if RATE_KEY_PATTERN.search(key):
        # Exception : si event_id commence par 'T', on n'exclut pas
        return not event_id.startswith("T")
    return False


def group_by_event_id(session: Session) -> Dict[str, List["BillingManual"]]:
    rows = session.execute(select(BillingManual)).scalars().all()
    groups: Dict[str, List[BillingManual]] = defaultdict(list)
    for bm in rows:
        groups[bm.event_id].append(bm)
    return groups

def _freeze_value(v: Any) -> Any:
    if isinstance(v, dict):
        return ("__DICT__", json.dumps(v, sort_keys=True, ensure_ascii=False))
    if isinstance(v, list):
        return ("__LIST__", tuple(_freeze_value(x) for x in v))
    if isinstance(v, tuple):
        return ("__TUPLE__", tuple(_freeze_value(x) for x in v))
    return v

def consensus_value_from_sources(key: str, sources: Iterable[Dict[str, Any]]) -> Tuple[bool, Any]:
    raw_vals: List[Any] = []
    for s in sources:
        if not s:
            continue
        v = s.get(key, None)
        if not is_missing(v):
            if isinstance(v, str):
                v = v.strip()
            raw_vals.append(v)

    if not raw_vals:
        return False, None

    frozen_vals = [_freeze_value(v) for v in raw_vals]
    unique = set(frozen_vals)
    if len(unique) == 1:
        return True, raw_vals[0]
    return False, None

# -------------------------
# Aliases d'event_id (T <-> 2 en 1ère position)
# -------------------------

# couples d’équivalences en 1ère position : "Txxxxx" <-> "2xxxxx"
ALIASES_FIRST_CHAR = {
    "T": "2",
    "2": "T",
    # Tu peux étendre ici si besoin :
    # "O": "0", "0": "O",
    # "I": "1", "1": "I",
    # "S": "5", "5": "S",
}

def get_alias_ids(event_id: str) -> List[str]:
    """
    Pour un event_id comme 'TFM1665', retourne ['2FM1665'].
    Pour '2FM1665', retourne ['TFM1665'].
    Sinon, liste vide.
    """
    if not event_id:
        return []
    first = event_id[0]
    if first in ALIASES_FIRST_CHAR:
        return [ALIASES_FIRST_CHAR[first] + event_id[1:]]
    return []

def load_billing_manuals_by_event_ids(session: Session, event_ids: List[str]) -> List["BillingManual"]:
    if not event_ids:
        return []
    rows = session.execute(
        select(BillingManual).where(BillingManual.event_id.in_(event_ids))
    ).scalars().all()
    return rows

# -------------------------
# Complétions (intègrent désormais les alias comme sources)
# -------------------------

def complete_event_no_priority(session: Session, event_id: str) -> Dict[str, Any]:
    """
    Complète tous les pays pour un event_id donné, en utilisant aussi
    les *alias* comme sources (ex: TFM1665 <-> 2FM1665).
    Les alias ne sont PAS modifiés dans cette passe : ils servent
    uniquement de références pour le consensus.
    """
    # Lignes du même event_id
    bms = session.execute(
        select(BillingManual).where(BillingManual.event_id == event_id)
    ).scalars().all()

    # Ajout des alias comme *sources* (pas cibles)
    alias_ids = get_alias_ids(event_id)
    alias_bms = load_billing_manuals_by_event_ids(session, alias_ids)

    if len(bms) + len(alias_bms) <= 1:
        return {"event_id": event_id, "updated": 0, "details": {}}

    # Collecte des clés candidates (hors exclusions)
    candidate_keys: Set[str] = set()
    for bm in (bms + alias_bms):
        ed = bm.event_detail or {}
        candidate_keys |= {k for k in ed.keys() if not key_is_excluded(k, bm.event_id)}


    updated_rows = 0
    details_per_row: Dict[int, Dict[str, Any]] = {}

    # sources = autres pays du même event_id + tous les alias (tous pays)
    alias_sources = [abm.event_detail or {} for abm in alias_bms]

    for bm in bms:
        target = copy.deepcopy(bm.event_detail) if bm.event_detail else {}

        same_event_other_countries = [
            other.event_detail or {} for other in bms if other.id != bm.id
        ]
        sources = same_event_other_countries + alias_sources

        applied: Dict[str, Any] = {}
        for key in candidate_keys:
            if key_is_excluded(key, bm.event_id):
                continue
            if not is_missing(target.get(key, None)):
                continue

            has_consensus, value = consensus_value_from_sources(key, sources)
            if has_consensus:
                target[key] = value
                applied[key] = value



        if applied:
            bm.event_detail = target
            details_per_row[bm.id] = applied
            updated_rows += 1

    if updated_rows:
        session.commit()

    return {"event_id": event_id, "updated": updated_rows, "details": details_per_row}

def complete_globally_no_priority(session: Session) -> Dict[str, Any]:
    """
    Parcourt tous les event_id présents ; pour chaque event, tente une complétion
    en utilisant aussi les alias comme sources (ex: Txxxxx <-> 2xxxxx).
    """
    groups = group_by_event_id(session)
    summary = {"updated_rows": 0, "updated_events": 0, "per_event": {}}

    for event_id, bms in groups.items():
        # On tente même s'il n'y a qu'un pays, car un alias peut exister
        before = summary["updated_rows"]
        result = complete_event_no_priority(session, event_id)
        summary["per_event"][event_id] = result
        summary["updated_rows"] += result["updated"]
        if summary["updated_rows"] > before:
            summary["updated_events"] += 1

    return summary
