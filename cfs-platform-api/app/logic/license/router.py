from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from logic.license.service import Service
from app.util.database import get_db
from logic.auth.dependencies import get_current_user
from logic.license.schemas import LicenseDetailUpdate

router = APIRouter()

@router.get("/")
async def get_license_by_client(
    client: int = Query(..., description="ID of the client"),
    current_user: dict = Depends(get_current_user),
    db_session: Session = Depends(get_db)
):
    service = Service(user_session = current_user, db_session = db_session)
    return service.get_license_by_client(client)

@router.get("/{license_id}")
async def get_license(
    license_id: int,
    current_user: dict = Depends(get_current_user),
    db_session: Session = Depends(get_db)
):
    service = Service(user_session = current_user, db_session = db_session)
    return service.get_license(license_id)

@router.put("/detail")
async def update_license_detail(
    license_detail_data: LicenseDetailUpdate,
    client: int = Query(..., description="ID of the client"),
    current_user: dict = Depends(get_current_user),
    db_session: Session = Depends(get_db)
):
    service = Service(user_session = current_user, db_session = db_session)
    return service.update_license_detail(client, license_detail_data)
