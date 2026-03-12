from sqlalchemy.orm import Session
from app.logic.billing_invoice.models import BillingInvoiceLine, CrossVerificationResult, ReviewQueue
from app.logic.billing_manual.models import BillingManual
from datetime import datetime

def _select_tier_entry(entries, qty) -> dict | None:
    """Sélectionne l'entrée de palier (tier) applicable en fonction de qty.
    Règle: premier palier dont qty <= ending_value; si au-dessus de tous, dernier palier."""
    tiers = []
    for e in entries:
        if not isinstance(e, dict):
            continue
        end = e.get("ending_value")
        if end is None:
            continue
        try:
            tiers.append((float(end), e))
        except (TypeError, ValueError):
            continue
    if not tiers:
        return None
    tiers.sort(key=lambda t: t[0])  # tri par ending_value croissant
    try:
        fqty = float(qty)
    except (TypeError, ValueError):
        return None

    for end, e in tiers:
        if fqty <= end:
            return e
    # qty au-dessus de tous les paliers: on choisit le dernier palier
    return tiers[-1][1]

def cross_verify_invoice_line(db: Session, invoice_line: BillingInvoiceLine):
    """
    Vérifie une ligne de facture et met à jour ou insère un CrossVerificationResult.
    Si mismatch, insère ou met à jour aussi une ReviewQueue.
    """
    # 1) Mapping éventuel de l'event_id: 'Txxxx' -> '2xxxx'
    event_id_to_use = invoice_line.event_id
    if event_id_to_use and event_id_to_use.startswith("T"):
        event_id_to_use = "2" + event_id_to_use[1:]

    manual_entries = db.query(BillingManual).filter(
        BillingManual.event_id == event_id_to_use,
        BillingManual.country == invoice_line.country
    ).all()

    match_found = False
    mismatch_reason = "No matching entry"
    description = (invoice_line.event_description or "").lower().strip()

    # 2) Contexte Domestic / International via la description
    is_domestic = description.endswith("domestique")
    is_international = description.endswith("international")

    # 3) Lecture du manual et détermination du rate
    for manual in manual_entries:
        details = manual.event_detail or {}

        for section in ["tiers", "rates"]:  # essayer d'abord 'tiers', puis 'rates'
            entries = details.get(section, [])
            if not isinstance(entries, list) or not entries:
                continue

            # Déterminer si cette section est tiered (présence de 'ending_value')
            has_tiers = (section == "tiers") or any(
                isinstance(e, dict) and "ending_value" in e for e in entries
            )

            # Sélection unique de l'entrée si tiered; sinon itération normale
            candidate_entries = []
            if has_tiers:
                selected = _select_tier_entry(entries, invoice_line.quantity_amount)
                if selected:
                    candidate_entries = [selected]
                else:
                    continue
            else:
                candidate_entries = entries

            for entry in candidate_entries:
                if not isinstance(entry, dict):
                    continue

                manual_rate = entry.get("rate")
                issuer = (entry.get("issuer") or "").lower()
                acquirer = (entry.get("acquirer") or "").lower()

                # Filtre Domestic/International
                if is_domestic and not ("domestic" in issuer or "domestic" in acquirer):
                    continue
                if is_international and ("domestic" in issuer or "domestic" in acquirer):
                    continue

                # (Optionnel) Filtrer par monnaie si dispo dans les deux côtés
                # currency = entry.get("currency")
                # if currency and getattr(invoice_line, "currency", None) and currency != invoice_line.currency:
                #     continue

                if manual_rate is None:
                    continue

                try:
                    f_manual_rate = float(manual_rate)
                    f_qty = float(invoice_line.quantity_amount)
                    f_rate = float(invoice_line.rate)
                    f_total = float(invoice_line.total_charge)
                except (TypeError, ValueError):
                    # données non numériques, on passe
                    continue

                expected_total = f_manual_rate * f_qty

                # tolérances
                RATE_EPS = 1e-3
                TOTAL_EPS = 1e-2

                if abs(f_manual_rate - f_rate) < RATE_EPS and abs(expected_total - f_total) < TOTAL_EPS:
                    match_found = True
                    mismatch_reason = None
                    break

            if match_found:
                break

        if match_found:
            break

    # 4) Upsert CrossVerificationResult
    existing_result = db.query(CrossVerificationResult).filter_by(invoice_line_id=invoice_line.id).first()
    if existing_result:
        existing_result.matched = "OK" if match_found else "MISMATCH"
        existing_result.mismatch_reason = None if match_found else mismatch_reason
        existing_result.checked_at = datetime.utcnow()
        result = existing_result
    else:
        result = CrossVerificationResult(
            invoice_line_id=invoice_line.id,
            matched="OK" if match_found else "MISMATCH",
            mismatch_reason=None if match_found else mismatch_reason,
            checked_at=datetime.utcnow()
        )
        db.add(result)

    # 5) ReviewQueue
    review = None
    existing_review = db.query(ReviewQueue).filter_by(invoice_line_id=invoice_line.id).first()

    if not match_found:
        if existing_review:
            existing_review.status = "pending"
            existing_review.updated_at = datetime.utcnow()
            db.add(existing_review)
            review = existing_review
        else:
            review = ReviewQueue(
                invoice_line_id=invoice_line.id,
                status="pending",
                created_at=datetime.utcnow()
            )
            db.add(review)
    else:
        if existing_review and existing_review.status != "complete":
            existing_review.status = "complete"
            existing_review.updated_at = datetime.utcnow()
            db.add(existing_review)
            review = existing_review

    return result, review

def process_cross_verification(db: Session, file_id: int = None):
    """
    Lance la vérification croisée sur toutes les lignes de factures.
    Si file_id est fourni, on ne traite que ce fichier.
    Insère les résultats dans CrossVerificationResult et ReviewQueue.
    """
    query = db.query(BillingInvoiceLine)
    if file_id:
        query = query.filter(BillingInvoiceLine.file_metadata_id == file_id)

    invoice_lines = query.all()

    for line in invoice_lines:
        result, review = cross_verify_invoice_line(db, line)
        db.add(result)
        if review:
            db.add(review)

    db.commit()
