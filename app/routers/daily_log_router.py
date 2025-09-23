from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.database import get_db
from app.schemas.daily_log import DailyLogCreate, DailyLogUpdate, DailyLogOut, FeedbackIn
from app.crud.daily_log_crud import create_daily_log, get_daily_log, get_daily_logs_by_patient, update_daily_log, delete_daily_log
from sqlalchemy.future import select
from app.models.daily_log import DailyLog

router = APIRouter(prefix="/daily_logs", tags=["Daily Logs"])

@router.post("/", response_model=DailyLogOut)
async def create_log(log: DailyLogCreate, db: AsyncSession = Depends(get_db)):
    return await create_daily_log(db, log)

@router.get("/{log_id}", response_model=DailyLogOut)
async def read_log(log_id: str, db: AsyncSession = Depends(get_db)):
    log = await get_daily_log(db, log_id)
    if not log:
        raise HTTPException(status_code=404, detail="Daily log not found")
    return log

@router.get("/patient/{patient_id}", response_model=List[DailyLogOut])
async def read_logs_by_patient(patient_id: str, db: AsyncSession = Depends(get_db)):
    return await get_daily_logs_by_patient(db, patient_id)

@router.put("/{log_id}", response_model=DailyLogOut)
async def update_log(log_id: str, log_update: DailyLogUpdate, db: AsyncSession = Depends(get_db)):
    updated_log = await update_daily_log(db, log_id, log_update)
    if not updated_log:
        raise HTTPException(status_code=404, detail="Daily log not found")
    return updated_log

#daily logs feedback 
@router.put("/{log_id}/patients/{patient_id}/feedback", response_model=DailyLogOut)
async def send_admin_feedback(
    log_id: int,
    patient_id: str,
    feedback_in: FeedbackIn,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(DailyLog).where(DailyLog.id == log_id, DailyLog.patient_id == patient_id)
    )
    daily_log = result.scalars().first()

    if not daily_log:
        raise HTTPException(status_code=404, detail="Daily log not found for this patient")

    daily_log.feedback = feedback_in.feedback
    await db.commit()
    await db.refresh(daily_log)

    return daily_log

# Get all feedbacks for a specific patient
@router.get("/patient/{patient_id}/feedbacks", response_model=List[DailyLogOut])
async def get_admin_feedback(patient_id: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(DailyLog).where(DailyLog.patient_id == patient_id, DailyLog.feedback != None)
    )
    logs_with_feedback = result.scalars().all()

    return logs_with_feedback

@router.delete("/{log_id}", response_model=DailyLogOut)
async def delete_log(log_id: str, db: AsyncSession = Depends(get_db)):
    deleted_log = await delete_daily_log(db, log_id)
    if not deleted_log:
        raise HTTPException(status_code=404, detail="Daily log not found")
    return deleted_log
