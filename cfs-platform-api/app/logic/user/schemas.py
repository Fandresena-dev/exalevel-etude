from pydantic import BaseModel, EmailStr
import datetime

class SuperUserPasswd(BaseModel):
    passwd: str

class UserLogin(BaseModel):
    email: EmailStr
    passwd: str

class UserCreate(BaseModel):
    email: EmailStr
    firstname: str | None
    lastname: str
    type: str
    telephone: str
    client_id: int

class UserUpdate(BaseModel):
    email: EmailStr | None = None
    firstname: str | None = None
    lastname: str | None = None
    type: str | None = None
    telephone: str | None = None
    client_id: int | None = None

class UserRead(BaseModel):
    id: int
    name: str
    email: EmailStr

    class Config:
        from_attributes = True
