from sqlalchemy import Column, String, Date, Integer
from sqlalchemy.orm import relationship
from app.models.base import Base

class Patient(Base):
    __tablename__ = "patients"
    patient_id = Column(String, primary_key=True, index=True)
    patient_name = Column(String, nullable=False)
    user_name = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    dob = Column(Date)
    email = Column(String)
    phone = Column(String)

    daily_logs = relationship("DailyLog", back_populates="patient")
    slots = relationship("Slot", back_populates="patient", lazy="joined")