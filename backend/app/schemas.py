from pydantic import BaseModel, ConfigDict
from datetime import datetime


# -----------------------------
# Medicine Base Schema
# -----------------------------
class MedicineBase(BaseModel):
    name: str
    dosage: str
    frequency: str
    reminder_time: str


# -----------------------------
# Schema for Creating Medicine
# -----------------------------
class MedicineCreate(MedicineBase):
    pass


# -----------------------------
# Schema for Updating Medicine
# -----------------------------
class MedicineUpdate(MedicineBase):
    pass


# -----------------------------
# Schema for Returning Medicine
# -----------------------------
class MedicineResponse(MedicineBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# -----------------------------
# Schema for Success Messages
# -----------------------------
class MessageResponse(BaseModel):
    message: str


class ReminderHistoryResponse(BaseModel):
    id: int
    medicine_id: int
    medicine_name: str
    dosage: str
    reminder_time: str
    triggered_at: datetime
    status: str

    model_config = ConfigDict(from_attributes=True)
