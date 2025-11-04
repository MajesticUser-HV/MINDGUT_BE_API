from pydantic import BaseModel
from datetime import date, datetime
from typing import Optional
import base64

class DailyLogBase(BaseModel):
    breakfast: Optional[str]
    lunch: Optional[str]
    dinner: Optional[str]
    snacks: Optional[str]
    water_intake: Optional[str] 
    weight: Optional[float]
    sleep_hours: Optional[float]
    exercise_type: Optional[str]
    exercise_duration: Optional[float]
    medication_intake: Optional[str]
    photo_meal: Optional[str] = None
    stool_pic: Optional[str] = None
    pdf_report: Optional[str] = None
    symptoms: Optional[str]
    pain_level: Optional[float]
    entered_date: date
    feedback: Optional[str] = None

class DailyLogCreate(DailyLogBase):
    patient_id: str

class DailyLogUpdate(DailyLogBase):
    pass

class FeedbackIn(BaseModel):
    feedback: str

class DailyLogOut(DailyLogBase):
    id: int
    patient_id: str
    photo_meal_timestamp: Optional[datetime]
    stool_pic_timestamp: Optional[datetime]
    pdf_report_timestamp: Optional[datetime]

    class Config:
        orm_mode = True

    @classmethod
    def from_orm_obj(cls, log):
        return cls(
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
