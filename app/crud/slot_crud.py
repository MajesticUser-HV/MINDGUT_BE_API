from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.slots import Slot
from app.schemas.slots import SlotCreate, SlotBook
from datetime import timedelta
from typing import List, Dict, Any
from sqlalchemy import select, Date, cast, delete
from uuid import UUID
from app.google_calendar import create_meet_event  # import service-account helper
from app.google_calendar_dummy import create_meet_event_dummy

async def create_slots(db: AsyncSession, payload: SlotCreate) -> list[Slot]:
    slots_to_create = []

    for slot_data in payload.slots_array:
        slot = Slot(
            slot_date=slot_data.slot_date,
            slot_start_date=slot_data.slot_start_date,
            slot_end_date=slot_data.slot_end_date,
            status="available",
            admin_id=payload.admin_id
        )
        db.add(slot)
        slots_to_create.append(slot)

    await db.commit()
    for slot in slots_to_create:
        await db.refresh(slot)

    return slots_to_create

async def get_available_slots(db: AsyncSession) -> dict:
    """
    Returns available slots with id, slot_date, start/end times grouped for response.
    """
    result = await db.execute(select(Slot).where(Slot.status == "available"))
    slots: list[Slot] = result.unique().scalars().all()

    if not slots:
        return {"admin_id": None, "slots_array": []}

    admin_id = slots[0].admin_id  # assuming same admin

    slots_array = [
        {
            "slot_id": str(slot.id),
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

async def delete_available_slots_by_admin(db: AsyncSession, admin_id: str):
    """
    Delete all available (unbooked) slots for a given admin_id.
    """
    query = delete(Slot).where(
        Slot.admin_id == admin_id,
        Slot.status == "available"   
    )
    result = await db.execute(query)
    await db.commit()
    return result.rowcount

async def book_slot(db: AsyncSession, payload: SlotBook) -> Slot | None:
    result = await db.execute(
        select(Slot).where(Slot.id == payload.slot_id, Slot.status == "available")
    )
    slot = result.scalars().first()

    if not slot:
        return None

    # Book the slot
    slot.status = "booked"
    slot.patient_id = payload.patient_id
    slot.video_call = payload.video_call

    db.add(slot)
    await db.commit()
    await db.refresh(slot)
    return slot

async def get_booked_slots(db: AsyncSession):
    result = await db.execute(
        select(Slot).where(Slot.status.in_(["booked", "approved"]))
    )
    slots = result.unique().scalars().all()
    return slots or []      

# Get booked/approved slots by patient_id
async def get_booked_slots_by_patient(db: AsyncSession, patient_id: str):
    result = await db.execute(
        select(Slot).where(
            Slot.status.in_(["booked", "approved"]),
            Slot.patient_id == patient_id
        )
    )
    return result.unique().scalars().all() or []

async def delete_booked_slot_by_id(db: AsyncSession, slot_id: UUID):
    """
    Delete a booked slot by its slot_id (only if status is 'booked' or 'approved').
    """
    stmt = select(Slot).where(
        Slot.id == slot_id,
        Slot.status.in_(["booked", "approved"]) 
    )
    res = await db.execute(stmt)
    slot = res.unique().scalar_one_or_none() 

    if not slot:
        return None

    del_query = delete(Slot).where(Slot.id == slot_id)
    await db.execute(del_query)
    await db.commit()

    return slot

async def approve_slot(db: AsyncSession, slot_id: str):
    result = await db.execute(select(Slot).where(Slot.id == slot_id))
    slot = result.scalars().first()

    if not slot:
        return None

    # Only approve booked slots
    if slot.status != "booked":
        return None

    meet_link = create_meet_event_dummy(slot.slot_start_date)

    slot.status = "approved"
    slot.video_call = True
    slot.meet_link = meet_link
    db.add(slot)
    await db.commit()
    await db.refresh(slot)

    return slot