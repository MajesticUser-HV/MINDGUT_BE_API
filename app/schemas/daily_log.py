from pydantic import BaseModel
from datetime import date
from typing import Optional

class DailyLogBase(BaseModel):
    breakfast: Optional[str]
    lunch: Optional[str]
    dinner: Optional[str]
    weight: Optional[float]
    sleep_hours: Optional[float]
    exercise_type: Optional[str]
    exercise_duration: Optional[float]
    medication_intake: Optional[str]
    photo_meal: Optional[bytes]   
    symptoms: Optional[str]
    pain_level: Optional[float]
    stool_pic: Optional[bytes]  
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
