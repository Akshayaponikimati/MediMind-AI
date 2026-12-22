from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from .database import Base


class Medicine(Base):
    __tablename__ = "medicines"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    dosage = Column(String, nullable=False)
    frequency = Column(String, nullable=False)
    reminder_time = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)


class ReminderHistory(Base):
    __tablename__ = "reminder_history"

    id = Column(Integer, primary_key=True, index=True)
    medicine_id = Column(Integer, nullable=False)
    medicine_name = Column(String, nullable=False)
    dosage = Column(String, nullable=False)
    reminder_time = Column(String, nullable=False)
    triggered_at = Column(DateTime, default=datetime.utcnow)
    status = Column(String, default="Triggered")
