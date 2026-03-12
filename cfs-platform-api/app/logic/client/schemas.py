from pydantic import BaseModel, EmailStr
import datetime

class ClientCreate(BaseModel):
    name: str
    email: EmailStr
    country_code: str
    address: str
    telephone: str
    license_type: str

class ClientUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    country_code: str | None = None
    address: str | None = None
    telephone: str | None = None
    license_type: str | None = None

class ClientRead(BaseModel):
    id: int
    name: str
    email: EmailStr

    class Config:
        from_attributes = True
