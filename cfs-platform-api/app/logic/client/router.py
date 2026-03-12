from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from logic.client.service import Service
from logic.license.service import Service as LicenseService

from app.util.database import get_db
from logic.auth.dependencies import get_current_user
from logic.client.schemas import ClientCreate, ClientUpdate

router = APIRouter()

@router.get("/")
async def get_clients(current_user: dict = Depends(get_current_user), db_session: Session = Depends(get_db)):
    service = Service(user_session = current_user, db_session = db_session)
    return service.get_clients()

@router.get("/{id}")
async def get_client(id: int, current_user: dict = Depends(get_current_user), db_session: Session = Depends(get_db)):
    service = Service(user_session = current_user, db_session = db_session)
    return service.get_client_by_id(id)

@router.get("/country/{country_code}")
async def get_client(country_code: str, current_user: dict = Depends(get_current_user), db_session: Session = Depends(get_db)):
    service = Service(user_session = current_user, db_session = db_session)
    return service.get_client_by_country_code(country_code)

@router.post("/")
async def create_client(client_data: ClientCreate, current_user: dict = Depends(get_current_user), db_session: Session = Depends(get_db)):
    service = Service(user_session = current_user, db_session = db_session)
    new_client = service.create_client(client_data)
    # Create the default license
    licenseService = LicenseService(user_session = current_user, db_session = db_session)
    new_license = licenseService.create_license(new_client)

    return new_client

@router.put("/{id}")
async def update_client(id: int, client_data: ClientUpdate, current_user: dict = Depends(get_current_user), db_session: Session = Depends(get_db)):
    service = Service(user_session = current_user, db_session = db_session)
    client = service.update_client(id, client_data)
    return client
