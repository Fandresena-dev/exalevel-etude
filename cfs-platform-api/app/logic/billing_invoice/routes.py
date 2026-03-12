
from fastapi import APIRouter, Query, Depends, HTTPException, Request
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from app.util.database import get_db
from app.logic.billing_invoice.models import ReviewQueue, FileMetadata
from app.logic.billing_invoice.validators import process_cross_verification
import app.logic.billing_invoice.services as services
from logic.auth.dependencies import get_current_user
from typing import Optional
from datetime import date

router = APIRouter()

@router.post("/ingest")
async def ingest_invoice(
    data: dict,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        keyS3 = data['keyS3']
        company = data['company']
        country = data['country']
        filename = data['filename']
        services.lauch_data_ingestion(keyS3, db, country, company, filename)
        return {"message": "Ingestion completed successfully"}
    except Exception as e:
        return {"error": str(e)}

@router.post("/cross-verify")
def run_cross_verification(
    file_id: Optional[int] = Query(None, description="ID du fichier à vérifier"),
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        process_cross_verification(db, file_id)
        return {"message": "Vérification croisée terminée"}
    except Exception as e:
        return {"error": str(e)}

@router.get("/review-queue")
def get_review_queue(invoice_id: Optional[int] = None, current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    try:
        return services.get_pending_review_items(db, invoice_id)
    except Exception as e:
        return {"error": str(e)}

@router.get("/reviews/pending-count")
def get_pending_review_count(current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    try:
        count = db.query(ReviewQueue).filter(ReviewQueue.status == "pending").count()
        return {"pending_count": count}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur récupération du nombre de fichier a revoir manuellement : {str(e)}")

@router.get("/metadata")
def get_metadata(current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    try:
        return db.query(FileMetadata).all()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur récupération des metadatas : {str(e)}")

@router.get("/invoice-by-client/{client_name}")
def get_invoices_by_client(
    client_name: str,
    request: Request,
    sort: str | None = Query(None),
    status: str | None = Query(None),      
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=200),
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    params = dict(request.query_params)
    params.pop("sort", None)
    params.pop("page", None)
    params.pop("page_size", None)
    params.pop("status", None)             

    return services.get_invoice_lines_dynamic(
        db=db,
        client_name=client_name,
        raw_filters=params,
        sort=sort,
        page=page,
        page_size=page_size,
        status=status,                      
    )

@router.get("/invoice-status-counts/{client_name}/{country_code}")
def invoice_status_counts(client_name: str, country_code: str, current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    try:
        return services.get_invoice_status_counts(client_name, country_code, db)
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/review-queue/resolve/by-invoice/{invoice_line_id}")
def resolve_review(invoice_line_id: int, reason: str = Query(...), current_user: dict = Depends(get_current_user),db: Session = Depends(get_db)):
    try:
        return services.resolve_review_by_invoice_line(invoice_line_id, reason, current_user, db)
    except ValueError as ve:
        raise HTTPException(status_code=404, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/review-queue/by-invoice/{invoice_line_id}")
def get_review_by_invoice(
    invoice_line_id: int,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    review = (
        db.query(ReviewQueue)
        .filter(ReviewQueue.invoice_line_id == invoice_line_id)
        .order_by(
            getattr(ReviewQueue, "updated_at", getattr(ReviewQueue, "resolved_at", None)).desc()
            if hasattr(ReviewQueue, "updated_at") or hasattr(ReviewQueue, "resolved_at")
            else ReviewQueue.id.desc()
        )
        .first()
    )

    if review is None:
        raise HTTPException(
            status_code=404,
            detail=f"No review found for invoice_line_id={invoice_line_id}",
        )

    return {
        "status": review.status,
        "reason": review.reason,
        "resolved_at": review.resolved_at,
        "resolved_by": review.resolved_by,
    }

@router.get("/invoice-summary")
def invoice_summary(db: Session = Depends(get_db)):
    try:
        return services.get_invoice_summary(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur récupération du summary : {str(e)}")

@router.get("/invoice-summary-filter")
def invoice_summary_filter(
    db: Session = Depends(get_db),
    country_code: Optional[str] = Query(None),
    company: Optional[str] = Query(None),
    ica: Optional[int] = Query(None, description="ICA number (BIGINT)"),
    billing_cycle_date_start: Optional[date] = Query(None, description="Date début (YYYY-MM-DD)"),
    billing_cycle_date_end: Optional[date] = Query(None, description="Date fin (YYYY-MM-DD), inclusif"),
):
    try:
        return services.get_invoice_summary_filter(
            db,
            country_code=country_code,
            source=company,
            ica=ica,
            billing_cycle_date_start=billing_cycle_date_start,
            billing_cycle_date_end=billing_cycle_date_end,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur récupération du summary : {str(e)}")

@router.delete("/invoice-summary/{file_metadata_id}")
def delete_invoice_summary_route(file_metadata_id: int, db: Session = Depends(get_db)):
    try:
        services.delete_invoice_summary(db, file_metadata_id)
        return {"detail": "Invoice summary deleted successfully"}
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur suppression du summary : {str(e)}")
