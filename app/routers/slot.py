from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Dict, Any
from app.database import get_db
from app.schemas.slots import SlotCreate, SlotBook, SlotOut, SlotOutFull
from app.crud.slot_crud import create_slots, get_available_slots, book_slot, approve_slot
from app.crud.slot_crud import book_slot as crud_book_slot, approve_slot, book_slot, get_booked_slots, delete_available_slots_by_admin, delete_booked_slot_by_id, get_booked_slots_by_patient
from sqlalchemy import select, Date
from uuid import UUID

router = APIRouter(prefix="/slots", tags=["Slots"])

#1.Add slots for a given day
@router.post("/", response_model=List[SlotOut])
async def add_slots_for_day(payload: SlotCreate, db: AsyncSession = Depends(get_db)):
    return await create_slots(db, payload)

@router.get("/available")
async def available_slots(db: AsyncSession = Depends(get_db)):
    """
    Get all available slots with slot_id included
    """
    return await get_available_slots(db)

@router.delete("/available")
async def delete_available_slots(admin_id: str = Query(...), db: AsyncSession = Depends(get_db)):
    """
    Delete all available (unbooked) slots for a given admin_id (passed as query param).
    Example: DELETE /slots/available?admin_id=A1
    """
    deleted_count = await delete_available_slots_by_admin(db, admin_id)
    if deleted_count == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No available slots found for this admin"
        )
    return {"message": f"{deleted_count} available slots deleted successfully."}

#4.Book a slot
@router.post("/book", response_model=SlotOut)
async def book_slot_endpoint(payload: SlotBook, db: AsyncSession = Depends(get_db)):
    slot = await crud_book_slot(db, payload)
    if not slot:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Slot not available"
        )
    return slot

@router.get("/booked", response_model=List[SlotOut])
async def get_booked_slots_endpoint(db: AsyncSession = Depends(get_db)):
    slots = await get_booked_slots(db)
    return slots

# Get booked/approved slots by patient_id
@router.get("/booked/patient/{patient_id}", response_model=List[SlotOut])
async def get_booked_slots_for_patient(patient_id: str, db: AsyncSession = Depends(get_db)):
    slots = await get_booked_slots_by_patient(db, patient_id)
    return slots

@router.delete("/booked/{slot_id}", response_model=SlotOut)
async def delete_booked_slot(slot_id: UUID, db: AsyncSession = Depends(get_db)):
    slot = await delete_booked_slot_by_id(db, slot_id)
    if not slot:
        raise HTTPException(status_code=404, detail="Booked slot not found or not booked")
    return slot

@router.put("/{slot_id}/approve", response_model=SlotOut)
async def approve_slot_endpoint(slot_id: str, db: AsyncSession = Depends(get_db)):
    slot = await approve_slot(db, slot_id)  # call the imported function
    if not slot:
        raise HTTPException(status_code=404, detail="Slot not found or not booked")
    return slot

    