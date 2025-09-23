from pydantic import BaseModel, EmailStr
from datetime import date
from typing import Optional

class AdminCreate(BaseModel):
    admin_name: str
    user_name: str
    password: str
    admin_id: str
    dob: date
    email: EmailStr
    phone: str

class AdminOut(BaseModel):
    admin_name: str
    user_name: str
    admin_id: str
    dob: date
    email: EmailStr
    phone: str

    class Config:
        orm_mode = True

class AdminLogin(BaseModel):
    user_name: str
    password: str

class AdminLoginResponse(BaseModel):
    message: str
    admin_id: Optional[str] = None
