from fastapi import APIRouter, Depends,HTTPException
from sqlalchemy.orm import Session
from typing import Optional
from datetime import datetime
import app.logic.fee_analysis.services as services
from app.logic.billing_invoice.models import BillingInvoiceLine
from app.logic.billing_manual.models import BillingManual
from app.util.database import get_db
from app.logic.billing_manual.category import categorize_fee, get_fee_category
from logic.auth.dependencies import get_current_user

router = APIRouter()

@router.get("/fees/summary")
def get_fees_summary(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    try:
        return services.get_fees_summary_service(db)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur serveur : {str(e)}")
    

@router.get("/dashboard/fees-trend")
def get_fees_trend(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    try:
        return services.get_fees_trend_service(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/dashboard/top_10_events")
def get_top_10_events(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    try:
        return services.get_top_10_events_service(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    

