import json
from typing import List

_category_path = "data/category.json"

def get_fee_category():
    with open(_category_path, 'r') as f:
        fee_category = json.load(f)
    return fee_category

def normalize_keyword(col: str, keyword: str) -> str:
    """
    Normalise les mots-clés par colonne (ex: 'annual' -> 'yearly' pour 'Billing frequency')
    """
    keyword = keyword.strip().lower()

    if col == "Billing frequency":
        mapping = {
            "annual": "yearly",
            "annually": "yearly",
            "semi-annual": "bi-annual",
            "biannual": "bi-annual",
            "quarter": "quarterly",
            "quarterly fee": "quarterly",
            "monthly fee": "monthly",
            "per transaction": "per trnx",
            "per txn": "per trnx",
            "txn": "trnx",
            "transaction-based": "per trnx",
            "volume-based": "volume (%)",
            "tiered volume": "volume (tiered)",
            "event-based": "per event",
            "onetime": "one-time"
        }
        return mapping.get(keyword, keyword)

    elif col == "Fee Type":
        mapping = {
            "one time": "one-time",
            "onetime": "one-time",
            "fixed fee": "fixed",
            "variable fee": "variable"
        }
        return mapping.get(keyword, keyword)

    return keyword

def extract_fee_category_info(code: str, bloc: List[str]) -> dict:
    """
    Extrait les catégories (Fee Type, Billing frequency, etc.) depuis un bloc de texte brut
    """
    joined = " ".join(bloc)
    line_lower = joined.lower()
    categories = get_fee_category()

    fee_category = {key: None for key in categories.keys()}

    for col, keywords in categories.items():
        for keyword, value in keywords.items():
            normalized_keyword = normalize_keyword(col, keyword)
            if normalized_keyword in line_lower:
                fee_category[col] = value
                break

    return fee_category


def categorize_fee(event_detail: dict, category_mapping=None) -> dict:
    """
    Retourne la catégorie du frais : Fixed ou Variable, en se basant sur Fee Type ou Billing frequency.
    """
    if category_mapping is None:
        category_mapping = get_fee_category()

    fee_type_raw = event_detail.get("fee_type", "").strip().lower()
    frequency_raw = event_detail.get("billing_frequency", "").strip().lower()

    # 1. Essaie de mapper directement à partir de Fee Type
    mapped_fee_type = category_mapping.get("fee_type", {}).get(fee_type_raw)

    if mapped_fee_type in ["Fixed", "Variable"]:
        return {
            "category": mapped_fee_type,
            "source": "fee_type"
        }

    # 2. Sinon, déduis à partir de Billing frequency
    freq_mapping = category_mapping.get("billing_frequency", {})

    fixed_keywords = {
        "daily", "weekly", "monthly", "quarterly", "semester", "yearly", "bi-weekly", "bi-monthly", "bi-annual"
    }
    variable_keywords = {
        "per trnx", "per event", "volume (%)", "volume (tiered)", "per trnx (tiered)", "transaction", "volume"
    }

    if frequency_raw in fixed_keywords:
        return {
            "category": "Fixed",
            "source": "billing_frequency"
        }
    elif frequency_raw in variable_keywords:
        return {
            "category": "Variable",
            "source": "billing_frequency"
        }

    return {
        "category": "Unknown",
        "source": "none"
    }
