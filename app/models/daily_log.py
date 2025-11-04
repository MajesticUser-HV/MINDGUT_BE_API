from sqlalchemy import Column, Integer, String, Float, Date, LargeBinary, ForeignKey, Text, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base
from app.models.patient import Patient

class DailyLog(Base):
    __tablename__ = "daily_logs"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    patient_id = Column(String, ForeignKey("patients.patient_id"))

    breakfast = Column(String, nullable=True)
    lunch = Column(String, nullable=True)
    dinner = Column(String, nullable=True)
    snacks = Column(String, nullable=True)

    water_intake = Column(String, nullable=True) 

    weight = Column(Float, nullable=True)
    sleep_hours = Column(Float, nullable=True)
    exercise_type = Column(String, nullable=True)
    exercise_duration = Column(Float, nullable=True)
    medication_intake = Column(String, nullable=True)

    photo_meal = Column(LargeBinary, nullable=True)
    photo_meal_timestamp = Column(DateTime, default=datetime.utcnow, nullable=True)

    stool_pic = Column(LargeBinary, nullable=True)
    stool_pic_timestamp = Column(DateTime, default=datetime.utcnow, nullable=True)

    pdf_report = Column(LargeBinary, nullable=True) 
    pdf_report_timestamp = Column(DateTime, default=datetime.utcnow, nullable=True)

    symptoms = Column(String, nullable=True)
    pain_level = Column(Float, nullable=True)
    entered_date = Column(Date, nullable=False)
    feedback = Column(Text, nullable=True)

    patient = relationship("Patient", back_populates="daily_logs")
