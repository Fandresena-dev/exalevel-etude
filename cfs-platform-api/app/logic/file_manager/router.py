from fastapi import FastAPI, APIRouter, Query, Depends, File, UploadFile, HTTPException, Form
from fastapi.responses import StreamingResponse
from .s3_client import s3, BUCKET_NAME
import uuid
from sqlalchemy.orm import Session
from logic.file_manager.service import Service
from app.util.database import get_db
from datetime import datetime
from logic.auth.dependencies import get_current_user
from logic.file_manager.schemas import FileUploadCreate

router = APIRouter()

@router.get("/")
async def retrieve_objects(path: str = Query(None, description="Filter by file path"), user_session: dict = Depends(get_current_user), session: Session = Depends(get_db)):
    return Service.get_objects(path, user_session, session)

@router.post("/")
async def create_object(object_data: FileUploadCreate, user_session: dict = Depends(get_current_user), session: Session = Depends(get_db)):
    service = Service(user_session, session)
    return service.create_object(object_data)

@router.post("/upload")
async def upload_file(file: UploadFile = File(...), path: str = Form(...), user_session: dict = Depends(get_current_user), db_session: Session = Depends(get_db)):
    sanitized_path = path.lstrip("/").rstrip("/")
    file_id = str(uuid.uuid4())
    key = f"{sanitized_path}/{file_id}_{file.filename}"

    s3.upload_fileobj(file.file, BUCKET_NAME, key)

    # Log file upload
#    log_data = {
#        'action': f"FILE_UPLOAD",
#        'detail': f"Name: {file.filename} uploaded. s3_key: {key}",
#        'level': 'INFO',
#        'user_name': f"{user_session['firstname']} {user_session['lastname']}"
#    }
#    LogService.feed_log(log_data, db_session)

    # Create the corresponding file object
    new_object = FileUploadCreate(
        path=f"/{sanitized_path}",
        object_name=file.filename,
        type="F",
        s3_key=key,
        client_id=user_session['client_id'],
        object_size=0
    )

    service = Service(user_session, db_session)
    service.create_object(new_object)

    return {"filename": file.filename, "s3_key": key}

@router.get("/download")
async def download_file(id: int = Query(None, description="object id"),
        user_session: dict = Depends(get_current_user),
        db_session: Session = Depends(get_db)):
    # Retrieve file metadata from DB
    service = Service(user_session, db_session)
    file_obj = service.get_object(id)

    if not file_obj:
       raise HTTPException(status_code=404, detail="File not found")

    s3_key = file_obj.s3_key

    # Streaming download from S3
    s3_response = s3.get_object(Bucket=BUCKET_NAME, Key=s3_key)

    return StreamingResponse(
        s3_response["Body"],
        media_type="application/octet-stream",
        headers={
            "Content-Disposition": f'attachment; filename="{file_obj.object_name}"'
        }
    )
