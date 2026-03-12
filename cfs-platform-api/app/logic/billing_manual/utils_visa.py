import re
from typing import Any, Dict, List, Optional, Tuple
import os
import openpyxl
import boto3
import tempfile
from typing import Any
from datetime import datetime, date
from decimal import Decimal

_EVENT_ID_RE = re.compile(r"^\s*([0-9A-Z]{5,})\s*-\s*$")  # ex: "6B1101042 -"
PERCENT_RE = re.compile(r"\d+(\.\d+)?\s*%")
_FEE_WORD_RE = re.compile(r"\bFEE\b", re.IGNORECASE)



def extract_fee_type_from_event_name(event_name: str) -> Optional[str]:
    """
    Finds the rightmost word 'FEE' in event_name and returns '<previous_word> FEE'.
    Example:
      '... - INCREMENTAL FEE' -> 'INCREMENTAL FEE'
    Returns None if not found or no previous word.
    """
    if not event_name or not isinstance(event_name, str):
        return None

    # Normalize spaces
    text = " ".join(event_name.strip().split())
    matches = list(_FEE_WORD_RE.finditer(text))
    if not matches:
        return None

    last = matches[-1]
    left_part = text[: last.start()].rstrip()
    if not left_part:
        return None

    # Get the last "word" before FEE (letters/numbers)
    prev_words = re.findall(r"[A-Za-z0-9]+(?:'[A-Za-z0-9]+)?", left_part)
    if not prev_words:
        return None

    prev = prev_words[-1].upper()
    return f"{prev} FEE"

def _is_table_header(a: Any, b: Any) -> bool:
    if not isinstance(a, str) or not isinstance(b, str):
        return False
    a_norm = a.strip().lower()
    b_norm = b.strip().lower().replace(" ", "")
    return a_norm == "description" and b_norm in {
        "fee/rate",
        "fee/rate:",
        "fee/rate1",
        "fee/rate2",
        "fee/rate3",
        "fee/rate4",
        "fee/rate5",
        "fee/rate6",
        "fee/rate7",
        "fee/rate8",
        "fee/rate9",
        "fee/rate10",
        "fee/rate11",
        "feerate",
        "fee/rate1,2",  # sometimes footnotes
        "flatrate",
        "feerate/flat",
        "fee/rate(flat)",
        "fee/rate(flatrate)",
        "fee/rate(rate)",
        "fee/rate(fee)",
        "fee/rate(usd)",
        "fee/rate(eur)",
        "fee/rate(gbp)",
        "fee/rate(mur)",
        "fee/rate(rs)",
        "fee/rate%",

        # variants you may encounter:
        "fee/rate",
        "fee/rate",
        "fee/rate",
        "fee/rate",
        "fee/rate",
        "fee/rate",
        "fee/rate",
        "fee/rate",
        "fee/rate",
        "fee/rate",

        # other common variants
        "fee/rate",
        "fee/rate",
        "fee/rate",
        "fee/rate",
        "fee/rate",
        "fee/rate",
        "fee/rate",
        "fee/rate",
        "fee/rate",
        "fee/rate",

        # "Fee / Rate" with spaces removed becomes "fee/rate" already
    }


def _row_values(ws, r: int, max_col: int) -> List[Any]:
    return [ws.cell(r, c).value for c in range(1, max_col + 1)]


def _is_heading_row(ws, r: int, max_col: int) -> bool:
    """Heuristic: heading rows are usually single text cell (A) and bold or merged-like."""
    vals = _row_values(ws, r, max_col)
    a = vals[0]
    if not isinstance(a, str):
        return False
    # only A has content
    if any(v is not None and str(v).strip() != "" for v in vals[1:]):
        return False

    a_clean = a.strip()
    if not a_clean:
        return False

    # common labels that are NOT headings
    if a_clean.lower() in {"description", "effective start date", "client type", "billing lines"}:
        return False

    # bold helps a lot
    if ws.cell(r, 1).font and ws.cell(r, 1).font.bold:
        return True

    # fallback: short lines that look like section titles
    # (you can tune this)
    return len(a_clean) >= 8 and len(a_clean) <= 80


def parse_billing_manual_excel(
    file_path: str,
    country_name: str,
    scheme: str = "Visa",
) -> Dict[str, Dict[str, Any]]:
    """
    Returns:
      {
        "<event_id_lower>": {
            "scheme": "...",
            "country": "...",
            "event_id": "...",
            "event_name": "...",
            "service_code": "<section title>",
            "section_context": {...},
            "rates_tables": [
                {"title": "...", "rows": [{"description": "...", "fee_rate": ...}, ...]},
                ...
            ],
        },
        ...
      }
    """
    wb = openpyxl.load_workbook(file_path, data_only=True)
    ws = wb.active
    max_row = ws.max_row
    max_col = ws.max_column

    structured: Dict[str, Dict[str, Any]] = {}

    # Current section context
    current_section_title: Optional[str] = None
    current_context_kv: Dict[str, Any] = {}
    current_rates_tables: List[Dict[str, Any]] = []
    pending_label: Optional[str] = None  # for lines like "Client Type" then value on next row


    current_client_type: str | None = None
    current_client_type = None



    # Helper to “attach” section context to each event
    def build_event_detail(event_id: str, event_name: str) -> Dict[str, Any]:
        fee_type_value = None

        # Extract first percentage from rates tables
        for table in current_rates_tables:
            for row in table.get("rows", []):
                fee_val = row.get("fee_rate")
                if isinstance(fee_val, str):
                    match = PERCENT_RE.search(fee_val)
                    if match:
                        fee_type_value = match.group().strip()
                        break
            if fee_type_value:
                break

        client_type_value = current_client_type
        fee_type_value = extract_fee_type_from_event_name(event_name)

        detail: Dict[str, Any] = {
            "scheme": scheme,
            "country": country_name,
            "event_id": event_id,
            "event_name": event_name,
            "service_code": current_section_title,
            "type": client_type_value,          # <-- extracted
            "fee_type": fee_type_value,         # <-- extracted
            "section_context": dict(current_context_kv),
            "rates_tables": list(current_rates_tables),
        }

        return {k: v for k, v in detail.items() if v is not None}


    # Start scanning (you said main header ends around row 60; we can start earlier safely)
    for r in range(1, max_row + 1):
        vals = _row_values(ws, r, max_col)
        a, b = vals[0], (vals[1] if max_col >= 2 else None)


        # ---- Explicit Client Type detection (row "Client Type", value is below it) ----
        if isinstance(a, str) and a.strip().lower() == "client type":
            rr = r + 1
            client_val = None

            # find the next non-empty value in column A
            while rr <= max_row:
                v = ws.cell(rr, 1).value
                if v is not None and str(v).strip() != "":
                    client_val = str(v).strip()
                    break
                rr += 1

            current_client_type = client_val
            current_context_kv["Client Type"] = client_val  # optional: keep it also in context
            continue


        # Detect new section heading
        if _is_heading_row(ws, r, max_col):
            # reset section context
            current_section_title = str(a).strip()
            current_context_kv = {}
            current_rates_tables = []
            pending_label = None
            continue

        # Detect "Description | Fee/Rate" tables
        if _is_table_header(a, b):
            table_title = current_section_title or "rates_table"
            rows: List[Dict[str, Any]] = []
            rr = r + 1

            # read until blank line OR until we hit another heading/table header
            while rr <= max_row:
                va = ws.cell(rr, 1).value
                vb = ws.cell(rr, 2).value if max_col >= 2 else None

                if va is None and vb is None:
                    break
                if _is_heading_row(ws, rr, max_col):
                    break
                if _is_table_header(va, vb):
                    break

                # stop if we reached Billing Lines list (event ids)
                if isinstance(va, str) and _EVENT_ID_RE.match(va.strip()):
                    break

                # capture row
                if va is not None or vb is not None:
                    rows.append(
                        {
                            "description": va,
                            "fee_rate": vb,
                        }
                    )
                rr += 1

            current_rates_tables.append({"title": table_title, "rows": rows})
            continue

        # Capture context key/value (many headers are "Label" in col A then value in next row col A)
        if isinstance(a, str) and (b is None or (isinstance(b, str) and not b.strip())):
            label = a.strip()
            if label and label.lower() not in {"billing lines", "description"}:
                pending_label = label
                continue

        if pending_label is not None:
            # if next line has a value in column A, store it
            if a is not None and not (isinstance(a, str) and a.strip().lower() in {"description"}):
                current_context_kv[pending_label] = a
                pending_label = None
                continue

        # Detect Billing Lines (events)
        if isinstance(a, str):
            m = _EVENT_ID_RE.match(a.strip())
            if m:
                event_id = m.group(1).strip()
                event_name = str(b).strip() if b is not None else ""
                structured[event_id.lower()] = build_event_detail(event_id, event_name)
                continue

    return structured


def get_billing_manual_info_visa(keyS3: str, country_name: str) -> dict:
    # 1) download file from S3 to a temp path (you probably already do this somewhere)
    #    Suppose you have local_path after download:
    local_path = download_from_s3_to_temp(keyS3)

    ext = os.path.splitext(local_path)[1].lower()
    if ext in {".xlsx", ".xlsm", ".xls"}:
        return parse_billing_manual_excel(
            file_path=local_path,
            country_name=country_name,
            scheme="Visa",  # or read from request
        )

    # else fallback to your existing PDF parser
    return get_billing_manual_info(keyS3, country_name)



def download_from_s3_to_temp(
    keyS3: str,
    region_name: str = "us-east-1",
) -> str:
    """
    Downloads a file from S3 and stores it in a temporary file.
    Returns the local file path.
    """


    aws_access_key="VOTRE_CLE_ICI"
    aws_secret_key="VOTRE_CLE_ICI"
    bucket="cfs-africa"
    key=keyS3

    # Create S3 client (same pattern as your existing function)
    s3 = boto3.client(
        "s3",
        aws_access_key_id=aws_access_key,
        aws_secret_access_key=aws_secret_key,
        region_name=region_name,
    )

    # Preserve original file extension
    _, ext = os.path.splitext(key)

    # Create temp file
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=ext)
    temp_file.close()

    # Download file directly
    s3.download_file(bucket, key, temp_file.name)

    return temp_file.name


def normalize(obj: Any) -> Any:

    # --- Dict ---
    if isinstance(obj, dict):
        return {
            str(k): normalize(v)
            for k, v in obj.items()
        }

    # --- List / Tuple / Set ---
    if isinstance(obj, (list, tuple, set)):
        return [normalize(i) for i in obj]

    # --- Datetime ---
    if isinstance(obj, (datetime, date)):
        return obj.isoformat()

    # --- Decimal (important for fees) ---
    if isinstance(obj, Decimal):
        return float(obj)

    # --- String cleaning ---
    if isinstance(obj, str):
        # Replace non-breaking space
        cleaned = obj.replace("\xa0", " ")

        # Remove weird invisible characters if needed
        cleaned = cleaned.strip()

        return cleaned

    # --- Everything else (int, float, bool, None) ---
    return obj