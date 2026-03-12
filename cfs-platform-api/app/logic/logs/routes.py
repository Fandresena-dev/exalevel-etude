from fastapi import APIRouter, Query, Depends
from sqlalchemy.orm import Session
from logic.logs.service import Service
from app.util.database import get_db
from logic.email.service import send_email_ses
from fastapi import HTTPException
from logic.auth.dependencies import get_current_user

router = APIRouter()

@router.get("/")
async def get_logs(current_user: dict = Depends(get_current_user), session: Session = Depends(get_db)):
    return Service.get_logs(current_user, session)
