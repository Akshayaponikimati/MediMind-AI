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