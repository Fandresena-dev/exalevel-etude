from pydantic import BaseModel, EmailStr
import datetime

class LicenseCreate(BaseModel):
    duration: int
    max_users: int
    date_start: datetime.datetime
    date_expiration: datetime.datetime
    is_active: bool
    client_id: int

class LicenseUpdate(BaseModel):
    duration: int
    max_users: int
    date_start: datetime.datetime
    date_expiration: datetime.datetime
    is_active: bool
    client_id: int

class LicenseDetailCreate(BaseModel):
    license_id: int
    license_token: str
    license_token_value: bool

class LicenseDetailUpdate(BaseModel):
    license_token: str
    license_token_value: bool
