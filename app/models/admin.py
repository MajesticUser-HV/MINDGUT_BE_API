from sqlalchemy import Column, String, Date
from app.models.base import Base
from sqlalchemy.orm import relationship

class Admin(Base):
    __tablename__ = "admins"

    admin_id = Column(String, primary_key=True, index=True)
    admin_name = Column(String, nullable=False)
    user_name = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    dob = Column(Date)
    email = Column(String)
    phone = Column(String)

    slots = relationship("Slot", back_populates="admin", lazy="joined")