# # app/routers/daily_log.py
# from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
# from sqlalchemy.ext.asyncio import AsyncSession
# from typing import List, Optional
# from datetime import date
# from app.database import get_db
# from app.models.daily_log import DailyLog
# from app.schemas.daily_log import DailyLogOut, FeedbackIn, DailyLogCreate, DailyLogUpdate
# from sqlalchemy.future import select
# from app.crud.daily_log_crud import (
#     create_daily_log,
#     get_daily_log,
#     get_daily_logs_by_patient,
#     update_daily_log,
#     delete_daily_log,
#     daily_log_to_dict
# )
# import base64

# router = APIRouter(prefix="/daily_logs", tags=["Daily Logs"])

# # Helper: Convert DB object to DailyLogOut with Base64 images
# def log_to_out(log: DailyLog) -> DailyLogOut:
#     return DailyLogOut(
#         id=log.id,
#         patient_id=log.patient_id,
#         breakfast=log.breakfast,
#         lunch=log.lunch,
#         dinner=log.dinner,
#         weight=log.weight,
#         sleep_hours=log.sleep_hours,
#         exercise_type=log.exercise_type,
#         exercise_duration=log.exercise_duration,
#         medication_intake=log.medication_intake,
#         photo_meal=base64.b64encode(log.photo_meal).decode("utf-8") if log.photo_meal else None,
#         stool_pic=base64.b64encode(log.stool_pic).decode("utf-8") if log.stool_pic else None,
#         symptoms=log.symptoms,
#         pain_level=log.pain_level,
#         entered_date=log.entered_date,
#         feedback=log.feedback
#     )

# # CREATE DAILY LOG
# @router.post("/", response_model=DailyLogOut)
# async def create_log(
#     patient_id: str = Form(...),
#     breakfast: Optional[str] = Form(None),
#     lunch: Optional[str] = Form(None),
#     dinner: Optional[str] = Form(None),
#     weight: Optional[float] = Form(None),
#     sleep_hours: Optional[float] = Form(None),
#     exercise_type: Optional[str] = Form(None),
#     exercise_duration: Optional[float] = Form(None),
#     medication_intake: Optional[str] = Form(None),
#     photo_meal: Optional[UploadFile] = File(None),
#     stool_pic: Optional[UploadFile] = File(None),
#     symptoms: Optional[str] = Form(None),
#     pain_level: Optional[float] = Form(None),
#     entered_date: date = Form(...),
#     db: AsyncSession = Depends(get_db)
# ):
#     # Convert uploaded files to Base64 strings
#     photo_b64 = base64.b64encode(await photo_meal.read()).decode("utf-8") if photo_meal else None
#     stool_b64 = base64.b64encode(await stool_pic.read()).decode("utf-8") if stool_pic else None

#     daily_log_create = DailyLogCreate(
#         patient_id=patient_id,
#         breakfast=breakfast,
#         lunch=lunch,
#         dinner=dinner,
#         weight=weight,
#         sleep_hours=sleep_hours,
#         exercise_type=exercise_type,
#         exercise_duration=exercise_duration,
#         medication_intake=medication_intake,
#         photo_meal=photo_b64,
#         stool_pic=stool_b64,
#         symptoms=symptoms,
#         pain_level=pain_level,
#         entered_date=entered_date
#     )
#     new_log = await create_daily_log(db, daily_log_create)
#     return log_to_out(new_log)

# # READ DAILY LOG BY ID
# @router.get("/{log_id}", response_model=DailyLogOut)
# async def read_log(log_id: int, db: AsyncSession = Depends(get_db)):
#     log = await get_daily_log(db, log_id)
#     if not log:
#         raise HTTPException(status_code=404, detail="Daily log not found")
#     return log_to_out(log)

# # READ DAILY LOGS BY PATIENT
# @router.get("/patient/{patient_id}", response_model=List[DailyLogOut])
# async def read_logs_by_patient(patient_id: str, db: AsyncSession = Depends(get_db)):
#     logs = await get_daily_logs_by_patient(db, patient_id)
#     return [log_to_out(log) for log in logs]

# # UPDATE DAILY LOG
# @router.put("/{log_id}", response_model=DailyLogOut)
# async def update_log(
#     log_id: int,
#     breakfast: Optional[str] = Form(None),
#     lunch: Optional[str] = Form(None),
#     dinner: Optional[str] = Form(None),
#     weight: Optional[float] = Form(None),
#     sleep_hours: Optional[float] = Form(None),
#     exercise_type: Optional[str] = Form(None),
#     exercise_duration: Optional[float] = Form(None),
#     medication_intake: Optional[str] = Form(None),
#     photo_meal: Optional[UploadFile] = File(None),
#     stool_pic: Optional[UploadFile] = File(None),
#     symptoms: Optional[str] = Form(None),
#     pain_level: Optional[float] = Form(None),
#     entered_date: Optional[date] = Form(None),
#     db: AsyncSession = Depends(get_db)
# ):
#     update_data = {}
#     if breakfast is not None: update_data["breakfast"] = breakfast
#     if lunch is not None: update_data["lunch"] = lunch
#     if dinner is not None: update_data["dinner"] = dinner
#     if weight is not None: update_data["weight"] = weight
#     if sleep_hours is not None: update_data["sleep_hours"] = sleep_hours
#     if exercise_type is not None: update_data["exercise_type"] = exercise_type
#     if exercise_duration is not None: update_data["exercise_duration"] = exercise_duration
#     if medication_intake is not None: update_data["medication_intake"] = medication_intake
#     if photo_meal is not None: update_data["photo_meal"] = base64.b64encode(await photo_meal.read()).decode("utf-8")
#     if stool_pic is not None: update_data["stool_pic"] = base64.b64encode(await stool_pic.read()).decode("utf-8")
#     if symptoms is not None: update_data["symptoms"] = symptoms
#     if pain_level is not None: update_data["pain_level"] = pain_level
#     if entered_date is not None: update_data["entered_date"] = entered_date

#     daily_log_update = DailyLogUpdate(**update_data)
#     updated_log = await update_daily_log(db, log_id, daily_log_update)
#     if not updated_log:
#         raise HTTPException(status_code=404, detail="Daily log not found")
#     return log_to_out(updated_log)

# # DELETE DAILY LOG
# @router.delete("/{log_id}", response_model=DailyLogOut)
# async def delete_log(log_id: int, db: AsyncSession = Depends(get_db)):
#     deleted_log = await delete_daily_log(db, log_id)
#     if not deleted_log:
#         raise HTTPException(status_code=404, detail="Daily log not found")
#     return log_to_out(deleted_log)

# # FEEDBACK
# @router.put("/{log_id}/patients/{patient_id}/feedback", response_model=DailyLogOut)
# async def send_admin_feedback(
#     log_id: int,
#     patient_id: str,
#     feedback_in: FeedbackIn,
#     db: AsyncSession = Depends(get_db)
# ):
#     log = await get_daily_log(db, log_id)
#     if not log or log.patient_id != patient_id:
#         raise HTTPException(status_code=404, detail="Daily log not found for this patient")
#     log.feedback = feedback_in.feedback
#     db.add(log)
#     await db.commit()
#     await db.refresh(log)
#     return log_to_out(log)

# @router.get("/patient/{patient_id}/feedbacks", response_model=List[DailyLogOut])
# async def get_admin_feedback(patient_id: str, db: AsyncSession = Depends(get_db)):
#     result = await db.execute(select(DailyLog).where(DailyLog.patient_id == patient_id, DailyLog.feedback != None))
#     logs = result.scalars().all()
#     return [log_to_out(log) for log in logs]

import base64
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional
from datetime import date, datetime
from app.database import get_db
from app.models.daily_log import DailyLog
from app.schemas.daily_log import DailyLogOut, FeedbackIn, DailyLogCreate, DailyLogUpdate
from sqlalchemy.future import select
from app.crud.daily_log_crud import (
    create_daily_log,
    get_daily_log,
    get_daily_logs_by_patient,
    update_daily_log,
    delete_daily_log,
)


router = APIRouter(prefix="/daily_logs", tags=["Daily Logs"])

def log_to_out(log: DailyLog) -> DailyLogOut:
    return DailyLogOut(
        id=log.id,
        patient_id=log.patient_id,
        breakfast=log.breakfast,
        lunch=log.lunch,
        dinner=log.dinner,
        snacks=log.snacks, 
        water_intake=log.water_intake,  
        weight=log.weight,
        sleep_hours=log.sleep_hours,
        exercise_type=log.exercise_type,
        exercise_duration=log.exercise_duration,
        medication_intake=log.medication_intake,
        photo_meal=base64.b64encode(log.photo_meal).decode("utf-8") if log.photo_meal else None,
        stool_pic=base64.b64encode(log.stool_pic).decode("utf-8") if log.stool_pic else None,
        pdf_report=base64.b64encode(log.pdf_report).decode("utf-8") if log.pdf_report else None, 
        symptoms=log.symptoms,
        pain_level=log.pain_level,
        entered_date=log.entered_date,
        feedback=log.feedback,

        photo_meal_timestamp=log.photo_meal_timestamp,
        stool_pic_timestamp=log.stool_pic_timestamp,
        pdf_report_timestamp=log.pdf_report_timestamp,
    )

# CREATE DAILY LOG
@router.post("/", response_model=DailyLogOut)
async def create_log(
    patient_id: str = Form(...),
    breakfast: Optional[str] = Form(None),
    lunch: Optional[str] = Form(None),
    dinner: Optional[str] = Form(None),
    snacks: Optional[str] = Form(None), 
    water_intake: Optional[str] = Form(None),  
    weight: Optional[float] = Form(None),
    sleep_hours: Optional[float] = Form(None),
    exercise_type: Optional[str] = Form(None),
    exercise_duration: Optional[float] = Form(None),
    medication_intake: Optional[str] = Form(None),
    photo_meal: Optional[UploadFile] = File(None),
    stool_pic: Optional[UploadFile] = File(None),
    pdf_report: Optional[UploadFile] = File(None), 
    symptoms: Optional[str] = Form(None),
    pain_level: Optional[float] = Form(None),
    entered_date: date = Form(...),
    db: AsyncSession = Depends(get_db)
):
    photo_b64 = base64.b64encode(await photo_meal.read()).decode("utf-8") if photo_meal else None
    stool_b64 = base64.b64encode(await stool_pic.read()).decode("utf-8") if stool_pic else None
    pdf_b64 = base64.b64encode(await pdf_report.read()).decode("utf-8") if pdf_report else None  

    daily_log_create = DailyLogCreate(
        patient_id=patient_id,
        breakfast=breakfast,
        lunch=lunch,
        dinner=dinner,
        snacks=snacks, 
        water_intake=water_intake,  
        weight=weight,
        sleep_hours=sleep_hours,
        exercise_type=exercise_type,
        exercise_duration=exercise_duration,
        medication_intake=medication_intake,
        photo_meal=photo_b64,
        stool_pic=stool_b64,
        pdf_report=pdf_b64,  
        symptoms=symptoms,
        pain_level=pain_level,
        entered_date=entered_date,
    )

    new_log = await create_daily_log(db, daily_log_create)

    if photo_meal:
        new_log.photo_meal_timestamp = datetime.utcnow()
    if stool_pic:
        new_log.stool_pic_timestamp = datetime.utcnow()
    if pdf_report:
        new_log.pdf_report_timestamp = datetime.utcnow()

    db.add(new_log)
    await db.commit()
    await db.refresh(new_log)

    return log_to_out(new_log)

# READ DAILY LOG BY ID
@router.get("/{log_id}", response_model=DailyLogOut)
async def read_log(log_id: int, db: AsyncSession = Depends(get_db)):
    log = await get_daily_log(db, log_id)
    if not log:
        raise HTTPException(status_code=404, detail="Daily log not found")
    return log_to_out(log)

# READ DAILY LOGS BY PATIENT
@router.get("/patient/{patient_id}", response_model=List[DailyLogOut])
async def read_logs_by_patient(patient_id: str, db: AsyncSession = Depends(get_db)):
    logs = await get_daily_logs_by_patient(db, patient_id)
    return [log_to_out(log) for log in logs]

# UPDATE DAILY LOG
@router.put("/{log_id}", response_model=DailyLogOut)
async def update_log(
    log_id: int,
    breakfast: Optional[str] = Form(None),
    lunch: Optional[str] = Form(None),
    dinner: Optional[str] = Form(None),
    snacks: Optional[str] = Form(None),  
    water_intake: Optional[str] = Form(None),  
    weight: Optional[float] = Form(None),
    sleep_hours: Optional[float] = Form(None),
    exercise_type: Optional[str] = Form(None),
    exercise_duration: Optional[float] = Form(None),
    medication_intake: Optional[str] = Form(None),
    photo_meal: Optional[UploadFile] = File(None),
    stool_pic: Optional[UploadFile] = File(None),
    pdf_report: Optional[UploadFile] = File(None), 
    symptoms: Optional[str] = Form(None),
    pain_level: Optional[float] = Form(None),
    entered_date: Optional[date] = Form(None),
    db: AsyncSession = Depends(get_db)
):
    update_data = {}
    if breakfast is not None: update_data["breakfast"] = breakfast
    if lunch is not None: update_data["lunch"] = lunch
    if dinner is not None: update_data["dinner"] = dinner
    if snacks is not None: update_data["snacks"] = snacks  
    if water_intake is not None: update_data["water_intake"] = water_intake 
    if weight is not None: update_data["weight"] = weight
    if sleep_hours is not None: update_data["sleep_hours"] = sleep_hours
    if exercise_type is not None: update_data["exercise_type"] = exercise_type
    if exercise_duration is not None: update_data["exercise_duration"] = exercise_duration
    if medication_intake is not None: update_data["medication_intake"] = medication_intake
    if photo_meal is not None:
        update_data["photo_meal"] = base64.b64encode(await photo_meal.read()).decode("utf-8")
        update_data["photo_meal_timestamp"] = datetime.utcnow() 
    if stool_pic is not None:
        update_data["stool_pic"] = base64.b64encode(await stool_pic.read()).decode("utf-8")
        update_data["stool_pic_timestamp"] = datetime.utcnow() 
    if pdf_report is not None:
        update_data["pdf_report"] = base64.b64encode(await pdf_report.read()).decode("utf-8")
        update_data["pdf_report_timestamp"] = datetime.utcnow() 
    if symptoms is not None: update_data["symptoms"] = symptoms
    if pain_level is not None: update_data["pain_level"] = pain_level
    if entered_date is not None: update_data["entered_date"] = entered_date

    daily_log_update = DailyLogUpdate(**update_data)
    updated_log = await update_daily_log(db, log_id, daily_log_update)
    if not updated_log:
        raise HTTPException(status_code=404, detail="Daily log not found")
    return log_to_out(updated_log)

# DELETE DAILY LOG
@router.delete("/{log_id}", response_model=DailyLogOut)
async def delete_log(log_id: int, db: AsyncSession = Depends(get_db)):
    deleted_log = await delete_daily_log(db, log_id)
    if not deleted_log:
        raise HTTPException(status_code=404, detail="Daily log not found")
    return log_to_out(deleted_log)

# FEEDBACK
@router.put("/{log_id}/patients/{patient_id}/feedback", response_model=DailyLogOut)
async def send_admin_feedback(
    log_id: int,
    patient_id: str,
    feedback_in: FeedbackIn,
    db: AsyncSession = Depends(get_db)
):
    log = await get_daily_log(db, log_id)
    if not log or log.patient_id != patient_id:
        raise HTTPException(status_code=404, detail="Daily log not found for this patient")
    log.feedback = feedback_in.feedback
    db.add(log)
    await db.commit()
    await db.refresh(log)
    return log_to_out(log)

@router.get("/patient/{patient_id}/feedbacks", response_model=List[DailyLogOut])
async def get_admin_feedback(patient_id: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(DailyLog).where(DailyLog.patient_id == patient_id, DailyLog.feedback != None))
    logs = result.scalars().all()
    return [log_to_out(log) for log in logs]
