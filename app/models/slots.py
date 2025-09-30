from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey, func
from sqlalchemy.dialects.postgresql import UUID
import uuid
from sqlalchemy.orm import relationship
from app.models.base import Base

class Slot(Base):
    __tablename__ = "slots"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    # date_time = Column(DateTime(timezone=True), nullable=False, index=True)
    status = Column(String, default="available", nullable=False)   # available/booked/approved
    
    slot_date = Column(DateTime(timezone=True), nullable=False)
    slot_start_date = Column(DateTime(timezone=True), nullable=False)
    slot_end_date = Column(DateTime(timezone=True), nullable=False)
    
    admin_id = Column(String, ForeignKey("admins.admin_id"), nullable=False)  # dietitian/admin who creates the slot
    patient_id = Column(String, ForeignKey("patients.patient_id"), nullable=True)

    video_call = Column(Boolean, default=False)
    meet_link = Column(String, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    admin = relationship("Admin", back_populates="slots", lazy="joined")
    patient = relationship("Patient", back_populates="slots", lazy="joined")
