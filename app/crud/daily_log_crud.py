# import base64
# from sqlalchemy.ext.asyncio import AsyncSession
# from sqlalchemy.future import select
# from app.models.daily_log import DailyLog
# from app.schemas.daily_log import DailyLogCreate, DailyLogUpdate
# from fastapi import HTTPException


# async def decode_base64_field(field_value: str, field_name: str) -> bytes | None:
#     """Safely decode a base64 string to bytes. Returns None if input is None or empty."""
#     if not field_value:
#         return None
#     try:
#         return base64.b64decode(field_value)
#     except Exception:
#         raise HTTPException(status_code=400, detail=f"Invalid base64 for field '{field_name}'")

# async def create_daily_log(db: AsyncSession, log: DailyLogCreate) -> DailyLog:
#     log_data = log.dict()

#     log_data["photo_meal"] = await decode_base64_field(log_data.get("photo_meal"), "photo_meal")
#     log_data["stool_pic"] = await decode_base64_field(log_data.get("stool_pic"), "stool_pic")

#     new_log = DailyLog(**log_data)
#     db.add(new_log)
#     await db.commit()
#     await db.refresh(new_log)
#     return new_log

# def daily_log_to_dict(log: DailyLog):
#     return {
#         "id": log.id,
#         "patient_id": log.patient_id,
#         "breakfast": log.breakfast,
#         "lunch": log.lunch,
#         "dinner": log.dinner,
#         "weight": log.weight,
#         "sleep_hours": log.sleep_hours,
#         "exercise_type": log.exercise_type,
#         "exercise_duration": log.exercise_duration,
#         "medication_intake": log.medication_intake,
#         "photo_meal": base64.b64encode(log.photo_meal).decode("utf-8") if log.photo_meal else None,
#         "symptoms": log.symptoms,
#         "pain_level": log.pain_level,
#         "stool_pic": base64.b64encode(log.stool_pic).decode("utf-8") if log.stool_pic else None,
#         "entered_date": log.entered_date.isoformat(),
#         "feedback": log.feedback,
#     }

# async def get_daily_log(db: AsyncSession, log_id: int) -> DailyLog | None:
#     result = await db.execute(select(DailyLog).where(DailyLog.id == log_id))
#     return result.scalar_one_or_none()

# async def get_daily_logs_by_patient(db: AsyncSession, patient_id: int) -> list[DailyLog]:
#     result = await db.execute(select(DailyLog).where(DailyLog.patient_id == patient_id))
#     return result.scalars().all()

# async def update_daily_log(db: AsyncSession, log_id: int, log_update: DailyLogUpdate) -> DailyLog | None:
#     log = await get_daily_log(db, log_id)
#     if not log:
#         return None

#     update_data = log_update.dict(exclude_unset=True)

#     update_data["photo_meal"] = await decode_base64_field(update_data.get("photo_meal"), "photo_meal")
#     update_data["stool_pic"] = await decode_base64_field(update_data.get("stool_pic"), "stool_pic")

#     for key, value in update_data.items():
#         setattr(log, key, value)

#     db.add(log)
#     await db.commit()
#     await db.refresh(log)
#     return log

# async def delete_daily_log(db: AsyncSession, log_id: int) -> DailyLog | None:
#     log = await get_daily_log(db, log_id)
#     if not log:
#         return None
#     await db.delete(log)
#     await db.commit()
#     return log

import base64
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.daily_log import DailyLog
from app.schemas.daily_log import DailyLogCreate, DailyLogUpdate
from fastapi import HTTPException

async def decode_base64_field(field_value: str, field_name: str) -> bytes | None:
    if not field_value:
        return None
    try:
        return base64.b64decode(field_value)
    except Exception:
        raise HTTPException(status_code=400, detail=f"Invalid base64 for field '{field_name}'")

async def create_daily_log(db: AsyncSession, log: DailyLogCreate) -> DailyLog:
    log_data = log.dict()

    log_data["photo_meal"] = await decode_base64_field(log_data.get("photo_meal"), "photo_meal")
    log_data["stool_pic"] = await decode_base64_field(log_data.get("stool_pic"), "stool_pic")
    log_data["pdf_report"] = await decode_base64_field(log_data.get("pdf_report"), "pdf_report")

    new_log = DailyLog(**log_data)
    db.add(new_log)
    await db.commit()
    await db.refresh(new_log)
    return new_log

async def get_daily_log(db: AsyncSession, log_id: int) -> DailyLog | None:
    result = await db.execute(select(DailyLog).where(DailyLog.id == log_id))
    return result.scalar_one_or_none()

async def get_daily_logs_by_patient(db: AsyncSession, patient_id: str) -> list[DailyLog]:
    result = await db.execute(select(DailyLog).where(DailyLog.patient_id == patient_id))
    return result.scalars().all()

async def update_daily_log(db: AsyncSession, log_id: int, log_update: DailyLogUpdate) -> DailyLog | None:
    log = await get_daily_log(db, log_id)
    if not log:
        return None

    update_data = log_update.dict(exclude_unset=True)

    update_data["photo_meal"] = await decode_base64_field(update_data.get("photo_meal"), "photo_meal")
    update_data["stool_pic"] = await decode_base64_field(update_data.get("stool_pic"), "stool_pic")
    update_data["pdf_report"] = await decode_base64_field(update_data.get("pdf_report"), "pdf_report")

    for key, value in update_data.items():
        setattr(log, key, value)

    db.add(log)
    await db.commit()
    await db.refresh(log)
    return log

async def delete_daily_log(db: AsyncSession, log_id: int) -> DailyLog | None:
    log = await get_daily_log(db, log_id)
    if not log:
        return None
    await db.delete(log)
    await db.commit()
    return log
