from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Dict, Any
from app.database import get_db
from app.schemas.slots import SlotCreate, SlotBook, SlotOut, SlotOutFull
from app.crud import slot_crud

router = APIRouter(prefix="/slots", tags=["Slots"])

#1.Add slots for a given day
@router.post("/", response_model=List[SlotOut])
async def add_slots_for_day(payload: SlotCreate, db: AsyncSession = Depends(get_db)):
    return await slot_crud.create_slots(db, payload)

@router.get("/available", response_model=Dict[str, Any])
async def get_all_available_slots(db: AsyncSession = Depends(get_db)):
    slots = await slot_crud.get_available_slots(db)  # This returns List[SlotOutFull]
    
    # Assuming all slots belong to the same admin_id (or pick the first's admin_id)
    admin_id = slots[0].admin_id if slots else None
    
    # Prepare slots array with only required fields
    slots_array = [
        {
            "slot_date": slot.slot_date,
            "slot_start_date": slot.slot_start_date,
            "slot_end_date": slot.slot_end_date
        }
        for slot in slots
    ]
    
    return {
        "admin_id": admin_id,
        "slots_array": slots_array
    }

#3.Book a slot
@router.post("/book", response_model=SlotOut)
async def book_slot(payload: SlotBook, db: AsyncSession = Depends(get_db)):
    slot = await slot_crud.book_slot(db, payload)
    if not slot:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Slot not available"
        )
    return slot

@router.put("/{slot_id}/approve", response_model=SlotOut)
async def approve_slot(slot_id: str, db: AsyncSession = Depends(get_db)):
    slot = await slot_crud.approve_slot(db, slot_id)
    if not slot:
        raise HTTPException(status_code=404, detail="Slot not found or not booked")
    return slot


    