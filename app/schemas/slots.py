from pydantic import BaseModel
from datetime import datetime, date
from typing import List, Optional
from uuid import UUID

class SlotTime(BaseModel):
    slot_date: datetime
    slot_start_date: datetime
    slot_end_date: datetime

class SlotsResponse(BaseModel):
    admin_id: str
    slots_array: List[SlotTime]

class SlotTimeRange(BaseModel):
    slot_date: datetime
    slot_start_date: datetime
    slot_end_date: datetime

class SlotPostRequest(BaseModel):
    date: date
    slotsArray: List[datetime]

class SlotBase(BaseModel):
    date_time: datetime
    status: str
    admin_id: str
    patient_id: Optional[str] = None
    video_call: Optional[bool] = False
    meet_link: Optional[str] = None

class SlotCreate(BaseModel):
    admin_id: str
    slots_array: List[SlotTimeRange]

class SlotBook(BaseModel):
    slot_id: UUID
    video_call: bool
    patient_id: str

class SlotOutFull(BaseModel):
    id: UUID
    slot_date: datetime
    slot_start_date: datetime
    slot_end_date: datetime
    status: str
    admin_id: str
    patient_id: Optional[str]
    video_call: bool
    meet_link: Optional[str]

class AvailableSlot(BaseModel):
    id: UUID
    slot_date: datetime
    slot_start_date: datetime
    slot_end_date: datetime

class AvailableSlotsResponse(BaseModel):
    admin_id: str
    slots_array: List[AvailableSlot]

class SlotOut(BaseModel):
    id: UUID
    slot_date: datetime
    slot_start_date: datetime
    slot_end_date: datetime
    status: str
    admin_id: str
    patient_id: Optional[str]
    video_call: bool
    meet_link: Optional[str]

    class Config:
        orm_mode = True
