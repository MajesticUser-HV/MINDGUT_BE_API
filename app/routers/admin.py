from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List
from app.database import get_db
from app.schemas.admin import AdminCreate, AdminOut, AdminLogin, AdminLoginResponse
from app.crud import admin as crud_admin
from app.models.patient import Patient
from app.models.daily_log import DailyLog
from app.schemas.daily_log import DailyLogOut

router = APIRouter(prefix="/admin", tags=["Admin"])

# REGISTER ADMIN
@router.post("/register", response_model=AdminOut)
async def register_admin(admin: AdminCreate, db: AsyncSession = Depends(get_db)):
    db_admin = await crud_admin.create_admin(db, admin)
    return db_admin

# LOGIN ADMIN
@router.post("/login", response_model=AdminLoginResponse)
async def login_admin(login_data: AdminLogin, db: AsyncSession = Depends(get_db)):
    db_admin = await crud_admin.authenticate_admin(db, login_data)
    if not db_admin:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return AdminLoginResponse(message="Login successful", admin_id=db_admin.admin_id)

# LIST PATIENTS WITH LOGS
@router.get("/patients_with_logs", response_model=List[dict])
async def patients_with_logs(db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Patient.patient_id, Patient.patient_name)
        .join(DailyLog, Patient.patient_id == DailyLog.patient_id)
        .distinct()
    )
    patients = result.all()
    
    patients_list = [{"patient_id": pid, "patient_name": pname} for pid, pname in patients]
    
    return patients_list

# VIEW DAILY LOGS FOR A PATIENT
@router.get("/patient_logs/{patient_id}", response_model=List[DailyLogOut])
async def patient_daily_logs(patient_id: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(DailyLog).where(DailyLog.patient_id == patient_id)
    )
    logs = result.scalars().all()
    if not logs:
        raise HTTPException(status_code=404, detail="No daily logs found for this patient")
    return logs