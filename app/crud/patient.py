from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.exc import SQLAlchemyError
from app.models.patient import Patient
from app.schemas.patient import PatientCreate, PatientLogin
from typing import Optional
import logging

logger = logging.getLogger(__name__)

#register patient
async def create_patient(db: AsyncSession, patient: PatientCreate) -> Patient:
    try:
        db_patient = Patient(
            patient_name=patient.patient_name,
            user_name=patient.user_name,
            password=patient.password, 
            patient_id=patient.patient_id,
            dob=patient.dob,
            email=patient.email,
            phone=patient.phone,
        )
        db.add(db_patient)
        await db.commit()
        await db.refresh(db_patient)
        return db_patient
    except SQLAlchemyError as e:
        await db.rollback()
        logger.error(f"Error creating patient: {e}")
        raise

#login patient
async def authenticate_patient(db: AsyncSession, login_data: PatientLogin) -> Optional[Patient]:
    query = select(Patient).where(
        Patient.user_name == login_data.user_name,
        Patient.password == login_data.password
    )
    result = await db.execute(query)
    return result.scalars().first()
