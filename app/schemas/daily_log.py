from pydantic import BaseModel
from datetime import date
from typing import Optional
import base64

class DailyLogBase(BaseModel):
    breakfast: Optional[str]
    lunch: Optional[str]
    dinner: Optional[str]
    weight: Optional[float]
    sleep_hours: Optional[float]
    exercise_type: Optional[str]
    exercise_duration: Optional[float]
    medication_intake: Optional[str]
    photo_meal: Optional[str] = None   
    symptoms: Optional[str]
    pain_level: Optional[float]
    stool_pic: Optional[str] = None    
    entered_date: date
    feedback: Optional[str] = None

class FeedbackIn(BaseModel):
    feedback: str

class DailyLogCreate(BaseModel):
    patient_id: str 
    breakfast: Optional[str]
    lunch: Optional[str]
    dinner: Optional[str]
    weight: Optional[float]
    sleep_hours: Optional[float]
    exercise_type: Optional[str]
    exercise_duration: Optional[float]
    medication_intake: Optional[str]
    photo_meal: Optional[str] = None    
    symptoms: Optional[str]
    pain_level: Optional[float]
    stool_pic: Optional[str] = None     
    entered_date: date

class DailyLogUpdate(DailyLogBase):
    pass

class DailyLogOut(DailyLogBase):
    id: int
    patient_id: str

    class Config:
        orm_mode = True

    @classmethod
    def from_orm_obj(cls, log):
        """Convert DB object to Pydantic model, encode images as Base64."""
        return cls(
            id=log.id,
            patient_id=log.patient_id,
            breakfast=log.breakfast,
            lunch=log.lunch,
            dinner=log.dinner,
            weight=log.weight,
            sleep_hours=log.sleep_hours,
            exercise_type=log.exercise_type,
            exercise_duration=log.exercise_duration,
            medication_intake=log.medication_intake,
            symptoms=log.symptoms,
            pain_level=log.pain_level,
            entered_date=log.entered_date,
            feedback=log.feedback,
            photo_meal=base64.b64encode(log.photo_meal).decode("utf-8") if log.photo_meal else None,
            stool_pic=base64.b64encode(log.stool_pic).decode("utf-8") if log.stool_pic else None,
        )
