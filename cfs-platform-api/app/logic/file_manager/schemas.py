from pydantic import BaseModel, EmailStr
import datetime

class FileUploadCreate(BaseModel):
    path: str
    object_name: str
    type: str
    object_size: int
    client_id: int
    s3_key: str
