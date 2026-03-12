from __future__ import annotations

import re
from typing import Optional, Dict, Tuple, List
from datetime import datetime, date, time
from decimal import Decimal
from sqlalchemy import func,cast, Date
from sqlalchemy.orm import Session
from datetime import datetime
from app.logic.billing_invoice.models import BillingInvoiceLine
from app.logic.billing_manual.models import BillingManual
from app.logic.billing_manual.category import categorize_fee, get_fee_category
from app.util.database import get_db


# -----------------------------
# Parsing de dates robuste
# -----------------------------
MONTHS = {
    "JAN": 1, "FEB": 2, "MAR": 3, "APR": 4, "MAY": 5, "JUN": 6,
    "JUL": 7, "AUG": 8, "SEP": 9, "OCT": 10, "NOV": 11, "DEC": 12,
}

def _parse_mon_day_year(text: str) -> Optional[datetime]:
    """Supporte 'DEC 26 2021', 'Dec 26, 2021', '26 DEC 2021'."""
    s = text.strip()

    # "DEC 26 2021" ou "Dec 26, 2021"
    m = re.match(r"^\s*([A-Za-z]{3})\s+(\d{1,2}),?\s+(\d{4})\s*$", s)
    if m:
        mon = MONTHS.get(m.group(1).upper())
        if mon:
            return datetime(int(m.group(3)), mon, int(m.group(2)))

    # "26 DEC 2021" (jour d'abord)
    m = re.match(r"^\s*(\d{1,2})\s+([A-Za-z]{3}),?\s+(\d{4})\s*$", s)
    if m:
        mon = MONTHS.get(m.group(2).upper())
        if mon:
            return datetime(int(m.group(3)), mon, int(m.group(1)))

    return None


def parse_date_any(x) -> Optional[datetime]:
    """
    Accepte datetime/date/str et plusieurs formats dont 'DEC 26 2021'.
    Retourne un datetime (minuit si x est un date). None si parsing impossible.
    """
    if x is None:
        return None
    if isinstance(x, datetime):
        return x
    if isinstance(x, date):
        return datetime.combine(x, time.min)
    if isinstance(x, str):
        s = x.strip()
        d = _parse_mon_day_year(s)
        if d:
            return d

        for fmt in [
            "%d/%m/%y %I:%M:%S %p",  # 01/07/18 12:00:00 AM (EU + 12h)
            "%m/%d/%y %I:%M:%S %p",  # 07/01/18 12:00:00 AM (US + 12h)
            "%Y-%m-%d %H:%M:%S",
            "%Y-%m-%d",
            "%Y%m%d",
            "%d/%m/%Y",
            "%m/%d/%Y",
            "%b %d %Y",      # "Dec 26 2021"
            "%b %d, %Y",     # "Dec 26, 2021"
            "%d %b %Y",      # "26 Dec 2021"
        ]:
            try:
                return datetime.strptime(s, fmt)
            except ValueError:
                continue
    return None


# -----------------------------
# Normalisation & utilitaires
# -----------------------------
def _norm_pair(event_id: Optional[str], country: Optional[str]) -> Optional[Tuple[str, str]]:
    if not event_id or not country:
        return None
    return (event_id.strip(), country.strip().upper())


def _to_float(value) -> Optional[float]:
    if value is None:
        return 0.0
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, Decimal):
        return float(value)
    try:
        return float(str(value))
    except Exception:
        return None


# -----------------------------
# Service principal
# -----------------------------
def get_fees_summary_service(db: Session) -> List[Dict]:
    """
    Regroupe par mois (YYYY-MM) :
      - total_fees
      - fixed (charges de type Fixed/Flat)
      - variable (charges de type Variable)
    """
    invoice_lines: List[BillingInvoiceLine] = db.query(BillingInvoiceLine).all()
    if not invoice_lines:
        return []

    # Construire la liste des paires (event_id, country) présentes dans les factures
    pairs = {
        _norm_pair(l.event_id, l.country)
        for l in invoice_lines
        if _norm_pair(l.event_id, l.country) is not None
    }
    pairs.discard(None)

    # Récupérer tous les BillingManual correspondants en 1 ou 2 requêtes
    if not pairs:
        return []

    event_ids = list({p[0] for p in pairs})
    countries = list({p[1] for p in pairs})

    manuals: List[BillingManual] = (
        db.query(BillingManual)
        .filter(BillingManual.event_id.in_(event_ids))
        .filter(BillingManual.country.in_(countries))
        .all()
    )
    manual_index: Dict[Tuple[str, str], BillingManual] = {
        _norm_pair(m.event_id, m.country): m for m in manuals
    }

    mapping = get_fee_category()
    grouped: Dict[str, Dict[str, float]] = {}

    for line in invoice_lines:
        billing_date = parse_date_any(getattr(line, "billing_cycle_date", None))
        if not billing_date:
            continue  # on ignore si la date est illisible

        pair = _norm_pair(getattr(line, "event_id", None), getattr(line, "country", None))
        if pair is None:
            continue

        manual = manual_index.get(pair)
        if not manual or not manual.event_detail:
            continue

        details = manual.event_detail

        # Déterminer Fixed/Variable via la logique métier
        cat_res = categorize_fee(details, mapping) or {}
        fee_category = cat_res.get("category")

        # Fallback simple si la catégorisation ne retourne rien
        if fee_category not in {"Fixed", "Variable"}:
            ft = (details.get("fee_type") or "").strip().lower()
            fee_category = "Fixed" if ("flat" in ft or "fixed" in ft) else "Variable"

        period = billing_date.strftime("%Y-%m")
        bucket = grouped.setdefault(period, {"period": period, "total_fees": 0.0, "fixed": 0.0, "variable": 0.0})

        total = _to_float(getattr(line, "total_charge", 0))
        if total is None:
            continue  # valeur non convertible → on ignore la ligne

        bucket["total_fees"] += total
        if fee_category == "Fixed":
            bucket["fixed"] += total
        else:
            bucket["variable"] += total

    # Sort par période + arrondi final
    final = []
    for period in sorted(grouped.keys()):
        row = grouped[period]
        final.append({
            "period": row["period"],
            "total_fees": round(row["total_fees"], 2),
            "fixed": round(row["fixed"], 2),
            "variable": round(row["variable"], 2),
        })

    return final


# -----------------------------
# Petit helper de diagnostic (optionnel)
# -----------------------------
def _debug_fees_summary_service(db: Session) -> Dict[str, int]:
    """
    À appeler ponctuellement pour localiser les pertes de lignes.
    """
    invoice_lines: List[BillingInvoiceLine] = db.query(BillingInvoiceLine).all()
    parsed_dates = 0
    matched_manuals = 0

    # index manuels
    pairs = {
        _norm_pair(l.event_id, l.country)
        for l in invoice_lines
        if _norm_pair(l.event_id, l.country) is not None
    }
    event_ids = list({p[0] for p in pairs})
    countries = list({p[1] for p in pairs})
    manuals = (
        db.query(BillingManual)
        .filter(BillingManual.event_id.in_(event_ids))
        .filter(BillingManual.country.in_(countries))
        .all()
    )
    manual_index = {_norm_pair(m.event_id, m.country): m for m in manuals}

    for l in invoice_lines:
        if parse_date_any(getattr(l, "billing_cycle_date", None)):
            parsed_dates += 1
        if manual_index.get(_norm_pair(l.event_id, l.country)):
            matched_manuals += 1

    return {
        "invoice_lines": len(invoice_lines),
        "with_parsed_date": parsed_dates,
        "with_matched_manual": matched_manuals,
    }

def get_fees_trend_service(db: Session):
    period_expr = func.to_char(cast(BillingInvoiceLine.billing_cycle_date, Date), 'YYYY-MM')

    results = (
        db.query(
            period_expr.label("period"),
            func.sum(BillingInvoiceLine.total_charge).label("total_fees")
        )
        .filter(BillingInvoiceLine.total_charge != None)
        .group_by(period_expr)
        .order_by(period_expr)
        .all()
    )

    return [
        {"period": r.period, "total_fees": float(r.total_fees)}
        for r in results
    ]

def get_top_10_events_service(db: Session):
    # On factorise les JSONB extractions
    fee_type_expr = BillingManual.event_detail["fee_type"].astext
    event_name_expr = BillingManual.event_detail["event_name"].astext

    results = (
        db.query(
            BillingInvoiceLine.event_id,
            func.sum(BillingInvoiceLine.total_charge).label("total"),
            fee_type_expr.label("fee_type"),
            event_name_expr.label("event_name")
        )
        .join(
            BillingManual,
            BillingManual.event_id == BillingInvoiceLine.event_id
        )
        .filter(BillingInvoiceLine.total_charge != None)
        .group_by(
            BillingInvoiceLine.event_id,
            fee_type_expr,
            event_name_expr
        )
        .order_by(func.sum(BillingInvoiceLine.total_charge).desc())
        .limit(10)
        .all()
    )

    return [
        {
            "event_id": r.event_id,
            "event_name": r.event_name,
            "fee_type": r.fee_type,
            "total_charge": float(r.total)
        }
        for r in results
    ]
