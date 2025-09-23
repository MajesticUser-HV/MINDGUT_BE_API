from pydantic import BaseModel, EmailStr
from datetime import date
from typing import Optional

class PatientBase(BaseModel):
    patient_name: str
    user_name: str
    email: EmailStr
    phone: str
    dob: date

class PatientCreate(PatientBase):
    password: str
    patient_id: str

class PatientOut(BaseModel):
    patient_id: str
    patient_name: str
    user_name: str
    dob: date
    email: str
    phone: str

    class Config:
        orm_mode = True

class PatientLogin(BaseModel):
    user_name: str
    password: str
