from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.patient import PatientCreate, PatientOut, PatientLogin
from app.crud.patient import create_patient, authenticate_patient
from app.database import get_db

router = APIRouter(prefix="/patients", tags=["Patients"])

#register endpoint
@router.post("/register", response_model=PatientOut)
async def register_patient(patient: PatientCreate, db: AsyncSession = Depends(get_db)):
    db_patient = await create_patient(db, patient)
    return db_patient

#login endpoint
@router.post("/login", response_model=PatientOut)
async def login_patient(login_data: PatientLogin, db: AsyncSession = Depends(get_db)):
    patient = await authenticate_patient(db, login_data)
    if not patient:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )
    return patient
