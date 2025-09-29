from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.models.slots import Slot
from app.schemas.slots import SlotCreate, SlotBook
from datetime import timedelta

from app.google_calendar import create_meet_event  # import service-account helper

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

async def get_available_slots(db: AsyncSession) -> list[Slot]:
    result = await db.execute(select(Slot).where(Slot.status == "available"))
    return result.unique().scalars().all()

async def get_available_slots_by_admin(db: AsyncSession, admin_id: str):
    result = await db.execute(
        select(Slot).where(Slot.status == "available", Slot.admin_id == admin_id)
    )
    return result.scalars().all()

async def book_slot(db: AsyncSession, payload: SlotBook) -> Slot | None:
    result = await db.execute(
        select(Slot).where(
            Slot.date_time == payload.date_time,
            Slot.status == "available"
        )
    )
    slot = result.scalars().first()
    if not slot:
        return None

    slot.status = "booked"
    slot.patient_id = payload.patient_id
    slot.video_call = payload.video_call
    db.add(slot)
    await db.commit()
    await db.refresh(slot)
    return slot

async def approve_slot(db: AsyncSession, slot_id: str):
    result = await db.execute(select(Slot).where(Slot.id == slot_id))
    slot = result.scalars().first()

    if not slot:
        return None

    # Only approve booked slots
    if slot.status != "booked":
        return None

    # Generate Google Meet event using service account
    meet_link = create_meet_event(slot.date_time)

    # Update slot in DB
    slot.status = "approved"
    slot.video_call = True
    slot.meet_link = meet_link
    db.add(slot)
    await db.commit()
    await db.refresh(slot)

    return slot
