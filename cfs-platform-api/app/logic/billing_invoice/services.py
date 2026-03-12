
from fastapi import HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.sql import exists
from sqlalchemy import and_, func, asc, desc, Table, MetaData, case, literal
from app.logic.billing_invoice.models import BillingInvoiceLine, ReviewQueue, FileMetadata, CrossVerificationResult
from app.logic.billing_invoice.ingestion import ingest_invoice_file
from typing import Optional, Any, Dict, List
from datetime import datetime, date, timedelta
import os 

from app.util.database import engine

# On charge la table t_client depuis la DB
metadata = MetaData()
ClientTable = Table("t_client", metadata, autoload_with=engine)

COLS = {
    "id": BillingInvoiceLine.id,
    "invoice_id": BillingInvoiceLine.id,
    "invoice_number": BillingInvoiceLine.invoice_number,
    "currency": BillingInvoiceLine.currency,
    "billing_cycle_date": BillingInvoiceLine.billing_cycle_date,  
    "invoice_ica": BillingInvoiceLine.invoice_ica,
    "activity_ica": BillingInvoiceLine.activity_ica,
    "billable_ica": BillingInvoiceLine.billable_ica,
    "collection_method": BillingInvoiceLine.collection_method,
    "service_code": BillingInvoiceLine.service_code,
    "service_code_desc": BillingInvoiceLine.service_code_desc,
    "period_start": BillingInvoiceLine.period_start,
    "period_end": BillingInvoiceLine.period_end,
    "original_invoice_number": BillingInvoiceLine.original_invoice_number,
    "event_id": BillingInvoiceLine.event_id,
    "event_description": BillingInvoiceLine.event_description,
    "affiliate": BillingInvoiceLine.affiliate,
    "uom": BillingInvoiceLine.uom,
    "quantity_amount": BillingInvoiceLine.quantity_amount,
    "rate": BillingInvoiceLine.rate,
    "charge": BillingInvoiceLine.charge,
    "tax_charge": BillingInvoiceLine.tax_charge,
    "total_charge": BillingInvoiceLine.total_charge,
    "vat_charge": BillingInvoiceLine.vat_charge,
    "vat_currency": BillingInvoiceLine.vat_currency,
    "vat_code": BillingInvoiceLine.vat_code,
    "vat_rate": BillingInvoiceLine.vat_rate,
    "sbf_text": BillingInvoiceLine.sbf_text,
    "country": BillingInvoiceLine.country,
}

NUMERIC_KEYS = {
    "id", "invoice_id",
    "quantity_amount","rate","charge","tax_charge","total_charge","vat_charge","vat_rate","invoice_number",
    "invoice_ica","activity_ica","billable_ica"
}
DATEISH_KEYS = {"billing_cycle_date","period_start","period_end"} 

def _coerce_value(field: str, op: str, value: Any):
    # conversion des types basiques pour éviter les comparaisons string sur Numeric
    if op == "in":
        if isinstance(value, str):
            parts = [p.strip() for p in value.split(",") if p.strip()]
        else:
            parts = list(value)
        if field in NUMERIC_KEYS:
            return [float(p) for p in parts]
        return parts

    if op in {"eq","gte","lte"} and field in NUMERIC_KEYS:
        return float(value)

    if op == "range":
        # "min,max" ou (min, max)
        if isinstance(value, str):
            parts = [p.strip() for p in value.split(",")]
            if len(parts) != 2: return None
            lo, hi = parts
        else:
            lo, hi = value
        if field in NUMERIC_KEYS:
            return (float(lo), float(hi))
        # dates en string ISO : on garde les strings
        return (lo, hi)

    if op == "isnull":
        s = str(value).lower()
        return s in ("1","true","yes","y")

    return value

def _build_predicate(key: str, value: Any):
    # key: "country", "event_description__icontains", "total_charge__gte", "billing_cycle_date__range", etc.
    if "__" in key:
        field, op = key.split("__", 1)
    else:
        field, op = key, "eq"

    col = COLS.get(field)
    if not col:
        return None

    op = op.lower()
    v = _coerce_value(field, op, value)

    if op == "eq":        return col == v
    if op == "in":        return col.in_(v) if v else None
    if op == "icontains": return col.ilike(f"%{v}%")
    if op == "startswith":return col.ilike(f"{v}%")
    if op == "gte":       return col >= v
    if op == "lte":       return col <= v
    if op == "isnull":    return col.is_(None) if v else col.is_not(None)
    if op == "range":
        lo, hi = v
        return and_(col >= lo, col <= hi)

    return None

def get_invoice_lines_dynamic(
    db: Session,
    client_name: str,
    raw_filters: Dict[str, Any],
    sort: str | None,
    page: int,
    page_size: int,
    status: Optional[str] = None,
):
    # Subqueries EXISTS corrélées (pas de jointure sur ReviewQueue → pas de doublons)
    pending_exists = exists().where(and_(
        ReviewQueue.invoice_line_id == BillingInvoiceLine.id,
        func.lower(ReviewQueue.status) == "pending",
    ))
    any_review_exists = exists().where(
        ReviewQueue.invoice_line_id == BillingInvoiceLine.id
    )

    # Statut dérivé côté SQL
    status_expr = case(
        (pending_exists, literal("pending")),
        (~any_review_exists, literal("completed")),
        else_=literal("completed"),
    ).label("status_final")

    # Base query: **tous** les fichiers du client (JOIN FileMetadata + filtre sur source)
    q_base = (
        db.query(
            BillingInvoiceLine.id.label("invoice_id"),
            BillingInvoiceLine.event_id,
            BillingInvoiceLine.billing_cycle_date.label("invoice_date"),
            BillingInvoiceLine.country,
            BillingInvoiceLine.event_description.label("description"),
            BillingInvoiceLine.rate,
            BillingInvoiceLine.quantity_amount.label("quantity"),
            BillingInvoiceLine.currency,
            BillingInvoiceLine.total_charge.label("total"),
            status_expr,
        )
        .join(FileMetadata, BillingInvoiceLine.file_metadata_id == FileMetadata.id)
        .filter(func.lower(FileMetadata.source) == client_name.lower())
    )

    # Filtre country (optionnel)
    country = raw_filters.pop("country", None)
    if country:
        q_base = q_base.filter(func.upper(BillingInvoiceLine.country) == country.upper())

    # Filtre status (sémantique claire)
    norm_status = (status or "").strip().lower()
    if norm_status == "pending":
        q_base = q_base.filter(pending_exists)
    elif norm_status == "completed":
        q_base = q_base.filter(~pending_exists)
    # "all" -> pas de filtre

    # Autres filtres dynamiques
    preds = []
    for k, v in raw_filters.items():
        if v in (None, "", "all"):
            continue
        pred = _build_predicate(k, v)
        if pred is not None:
            preds.append(pred)
    if preds:
        q_base = q_base.filter(and_(*preds))

    # Total (lignes uniques)
    total = q_base.with_entities(BillingInvoiceLine.id).distinct().count()

    # Tri
    SORT_COLS = {
        "invoice_id": BillingInvoiceLine.id,
        "event_id": BillingInvoiceLine.event_id,
        "invoice_date": BillingInvoiceLine.billing_cycle_date,
        "country": BillingInvoiceLine.country,
        "total_charge": BillingInvoiceLine.total_charge,
        "rate": BillingInvoiceLine.rate,
        "quantity": BillingInvoiceLine.quantity_amount,
    }
    q_items = q_base
    if sort:
        is_desc = sort.startswith("-")
        key = sort[1:] if is_desc else sort
        col = SORT_COLS.get(key)
        if col is not None:
            q_items = q_items.order_by(desc(col) if is_desc else asc(col))

    # Pagination
    items = q_items.offset((page - 1) * page_size).limit(page_size).all()

    def to_dict(r):
        return {
            "invoice_id": r.invoice_id,
            "event_id": r.event_id,
            "invoice_date": r.invoice_date,
            "country": r.country,
            "description": r.description,
            "rate": float(r.rate) if r.rate is not None else None,
            "quantity": float(r.quantity) if r.quantity is not None else None,
            "currency": r.currency,
            "total": float(r.total) if r.total is not None else None,
            "status": r.status_final,  # "pending" | "completed" | "no_review"
        }

    return {
        "items": [to_dict(x) for x in items],
        "total": total,
        "page": page,
        "page_size": page_size,
    }

def get_pending_review_items(db: Session, invoice_line_id: Optional[int] = None):
    filters = [
        ReviewQueue.status == "pending",
        BillingInvoiceLine.id.isnot(None)
    ]

    if invoice_line_id:
        filters.append(BillingInvoiceLine.id == invoice_line_id)

    results = db.query(
        ReviewQueue.invoice_line_id.label("review_id"),
        BillingInvoiceLine.event_id,
        BillingInvoiceLine.billing_cycle_date,
        BillingInvoiceLine.country,
        BillingInvoiceLine.event_description,
        BillingInvoiceLine.rate,
        BillingInvoiceLine.quantity_amount,
        BillingInvoiceLine.currency,
        BillingInvoiceLine.total_charge,
        ReviewQueue.status
    ).outerjoin(
        BillingInvoiceLine,
        BillingInvoiceLine.id == ReviewQueue.invoice_line_id
    ).filter(
        and_(*filters)
    ).all()

    return [
        {
            "invoice_id": r.review_id,
            "event_id": r.event_id,
            "invoice_date":r.billing_cycle_date,
            "country": r.country,
            "description": r.event_description,
            "rate": float(r.rate) if r.rate is not None else None,
            "quantity": float(r.quantity_amount) if r.quantity_amount is not None else None,
            "currency": r.currency,
            "total": float(r.total_charge) if r.total_charge is not None else None,
            "status": r.status
        }
        for r in results
    ]

def lauch_data_ingestion(keyS3:str, db:Session, country:str, company:str, filename:str):
    aws_access_key = os.getenv("AWS_ACCESS_KEY_ID")
    aws_secret_key = os.getenv("AWS_SECRET_ACCESS_KEY")
    bucket = os.getenv("AWS_S3_BUCKET_NAME")
    key=keyS3

    if (aws_access_key is None or aws_secret_key is None or bucket is None):
        raise ValueError("AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY and AWS_S3_BUCKET_NAME must be set")

    ingest_invoice_file(
        aws_access_key=aws_access_key,
        aws_secret_key=aws_secret_key,
        bucket=bucket,
        key=key,
        db=db,
        country=country,
        company=company,
        filename=filename
    )

def get_invoices_by_client_service(
    client_name: str,
    db: Session,
    status: str = None,
    invoice_id: int = None,
    invoice_date: str = None
):
    # Récupère le dernier fichier pour ce client
    metadata = (
        db.query(FileMetadata)
        .filter(FileMetadata.source == client_name)
        .order_by(FileMetadata.uploaded_at.desc())
        .first()
    )

    if not metadata:
        raise ValueError(f"Aucun fichier trouvé pour le client '{client_name}'")

    # Requête de base avec jointure sur ReviewQueue
    results_query = (
        db.query(
            BillingInvoiceLine.id.label("invoice_id"),
            BillingInvoiceLine.event_id,
            BillingInvoiceLine.billing_cycle_date.label("invoice_date"),
            BillingInvoiceLine.country,
            BillingInvoiceLine.event_description.label("description"),
            BillingInvoiceLine.rate,
            BillingInvoiceLine.quantity_amount.label("quantity"),
            BillingInvoiceLine.currency,
            BillingInvoiceLine.total_charge.label("total"),
            ReviewQueue.status
        )
        .outerjoin(ReviewQueue, ReviewQueue.invoice_line_id == BillingInvoiceLine.id)
        .filter(BillingInvoiceLine.file_metadata_id == metadata.id)
    )

    # Filtres dynamiques
    if status == "completed":
        results_query = results_query.filter(ReviewQueue.status == None)
    elif status:
        results_query = results_query.filter(ReviewQueue.status == status)

    if invoice_id:
        results_query = results_query.filter(BillingInvoiceLine.id == invoice_id)
    if invoice_date:
        results_query = results_query.filter(
            BillingInvoiceLine.billing_cycle_date.like(f"%{invoice_date}%")
        )

    results = results_query.all()

    # Formatage final
    return [
        {
            "invoice_id": r.invoice_id,
            "event_id": r.event_id,
            "invoice_date": r.invoice_date,
            "country": r.country,
            "description": r.description,
            "rate": float(r.rate) if r.rate is not None else None,
            "quantity": float(r.quantity) if r.quantity is not None else None,
            "currency": r.currency,
            "total": float(r.total) if r.total is not None else None,
            "status": r.status or "completed"  # fallback si null
        }
        for r in results
    ]

def get_invoice_status_counts(client_name: str, country_code: str, db: Session) -> dict:
    try:
        # Nombre de factures encore en attente (pending)
        pending_count = (
            db.query(func.count())
            .select_from(ReviewQueue)
            .join(BillingInvoiceLine, ReviewQueue.invoice_line_id == BillingInvoiceLine.id)
            .join(FileMetadata, BillingInvoiceLine.file_metadata_id == FileMetadata.id)
            .filter(
                ReviewQueue.status == "pending",
                BillingInvoiceLine.country == country_code,
                FileMetadata.source == client_name,
            )
            .scalar()
        )

        # Nombre total de factures
        total_count = (
            db.query(func.count())
            .select_from(BillingInvoiceLine)
            .join(FileMetadata, BillingInvoiceLine.file_metadata_id == FileMetadata.id)
            .filter(
                BillingInvoiceLine.country == country_code,
                FileMetadata.source == client_name,
            )
            .scalar()
        )

        completed_count = total_count - pending_count

        return {
            "pending": pending_count,
            "completed": completed_count,
        }

    except Exception as e:
        raise RuntimeError(f"Erreur lors du comptage : {str(e)}")

def resolve_review_by_invoice_line(invoice_line_id: int, reason: str,current_user:dict, db: Session) -> dict:
    review = (
        db.query(ReviewQueue)
        .filter(
            ReviewQueue.invoice_line_id == invoice_line_id,
            ReviewQueue.status == "pending"
        )
        .first()
    )

    if not review:
        raise ValueError("No pending review for this invoice_line_id")

    review.status = "completed"
    review.resolved_at = datetime.utcnow()
    review.reason = reason 
    review.resolved_by = f"{current_user.get('firstname', '')} {current_user.get('lastname', '')}".strip()

    db.commit()

    return {"message": "Review resolved"}

def get_invoice_summary(db: Session) -> List[Dict]:
    """
    Retourne: Date d'upload | ICA number | Nombre de lignes | Company | Country code
    Jointure: BillingInvoiceLine -> FileMetadata -> Client (par source == name)
    """
    results = (
        db.query(
            BillingInvoiceLine.billing_cycle_date.label("billing_cycle_date"),
            BillingInvoiceLine.invoice_ica.label("ica_number"),
            func.count(BillingInvoiceLine.id).label("number_of_lines"),
            FileMetadata.source.label("company"),
            FileMetadata.filename.label("filename"),
            ClientTable.c.country_code.label("country_code"),
        )
        .join(FileMetadata, FileMetadata.id == BillingInvoiceLine.file_metadata_id)
        .outerjoin(ClientTable, ClientTable.c.name == FileMetadata.source)
        .group_by(
            BillingInvoiceLine.billing_cycle_date,
            BillingInvoiceLine.invoice_ica,
            FileMetadata.source,
            FileMetadata.filename,
            ClientTable.c.country_code
        )
        .order_by(BillingInvoiceLine.billing_cycle_date.desc(), BillingInvoiceLine.invoice_ica)
        .all()
    )

    return [
        {
            "billing_cycle_date": r.billing_cycle_date,
            "ica_number": r.ica_number,
            "number_of_lines": int(r.number_of_lines),
            "company": r.company,
            "filename": r.filename,
            "country_code": r.country_code,
        }
        for r in results
    ]

def get_invoice_summary_filter(
    db: Session,
    country_code: Optional[str] = None,
    source: Optional[str] = None,
    ica: Optional[int] = None,
    billing_cycle_date_start: Optional[date] = None,
    billing_cycle_date_end: Optional[date] = None,
) -> List[Dict]:
    """
    Retourne un résumé des invoices avec possibilité de filtrer par pays, source, ICA et/ou période.
    """
    q = (
        db.query(
            BillingInvoiceLine.billing_cycle_date.label("billing_cycle_date"),
            BillingInvoiceLine.invoice_ica.label("ica_number"),
            func.count(BillingInvoiceLine.id).label("number_of_lines"),
            FileMetadata.source.label("company"),
            FileMetadata.filename.label("filename"),
            ClientTable.c.country_code.label("country_code"),
            FileMetadata.id.label("file_metadata_id"),
        )
        .join(FileMetadata, FileMetadata.id == BillingInvoiceLine.file_metadata_id)
        .outerjoin(ClientTable, ClientTable.c.name == FileMetadata.source)
    )

    # Filtre pays (optionnel)
    if country_code:
        q = q.filter(ClientTable.c.country_code == country_code)

    # Filtre source (optionnel)
    if source:
        q = q.filter(FileMetadata.source == source)

    # Filtre ICA (optionnel)
    if ica is not None:
        q = q.filter(BillingInvoiceLine.invoice_ica == ica)

    # Filtre dates (optionnel)
    if billing_cycle_date_start:
        q = q.filter(BillingInvoiceLine.billing_cycle_date >= billing_cycle_date_start)
    if billing_cycle_date_end:
        q = q.filter(
            BillingInvoiceLine.billing_cycle_date < (billing_cycle_date_end + timedelta(days=1))
        )

    q = q.group_by(
        BillingInvoiceLine.billing_cycle_date,
        BillingInvoiceLine.invoice_ica,
        FileMetadata.source,
        FileMetadata.filename,
        ClientTable.c.country_code,
        FileMetadata.id,
    ).order_by(
        BillingInvoiceLine.billing_cycle_date.desc(),
        BillingInvoiceLine.invoice_ica,
    )

    rows = q.all()
    return [
        {
            "billing_cycle_date": r.billing_cycle_date,
            "ica_number": r.ica_number,
            "number_of_lines": int(r.number_of_lines),
            "company": r.company,
            "filename": r.filename,
            "country_code": r.country_code,
            "file_metadata_id": r.file_metadata_id,
        }
        for r in rows
    ]

def delete_invoice_summary(db: Session, file_metadata_id: int) -> None:
    """
    Supprime un fichier (FileMetadata) et toutes les données liées :
      - ReviewQueue
      - CrossVerificationResult
      - BillingInvoiceLine
      - FileMetadata
    """
    file_meta = db.query(FileMetadata).filter(FileMetadata.id == file_metadata_id).first()
    if not file_meta:
        raise HTTPException(status_code=404, detail="File metadata not found")

    # Récupérer les IDs des invoice_line liés
    invoice_line_ids = db.query(BillingInvoiceLine.id).filter(
        BillingInvoiceLine.file_metadata_id == file_metadata_id
    ).all()
    invoice_line_ids = [row[0] for row in invoice_line_ids]

    if invoice_line_ids:
        # 1. Supprimer les ReviewQueue liés
        db.query(ReviewQueue).filter(
            ReviewQueue.invoice_line_id.in_(invoice_line_ids)
        ).delete(synchronize_session=False)

        # 2. Supprimer les CrossVerificationResult liés
        db.query(CrossVerificationResult).filter(
            CrossVerificationResult.invoice_line_id.in_(invoice_line_ids)
        ).delete(synchronize_session=False)

        # 3. Supprimer les BillingInvoiceLine liés
        db.query(BillingInvoiceLine).filter(
            BillingInvoiceLine.file_metadata_id == file_metadata_id
        ).delete(synchronize_session=False)

    # 4. Supprimer le FileMetadata
    db.delete(file_meta)

    db.commit()
