from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional
from uuid import UUID

class SlotBase(BaseModel):
    date_time: datetime
    status: str
    admin_id: str
    patient_id: Optional[str] = None
    video_call: Optional[bool] = False
    meet_link: Optional[str] = None

class SlotCreate(BaseModel):
    admin_id: str
    slots_array: List[datetime]

class SlotBook(BaseModel):
    date_time: datetime
    video_call: bool
    patient_id: str

class SlotOut(BaseModel):
    id: UUID
    date_time: datetime
    status: str
    admin_id: str
    patient_id: Optional[str]
    video_call: bool
    meet_link: Optional[str]

    class Config:
        orm_mode = True
