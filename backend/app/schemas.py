from pydantic import BaseModel, ConfigDict, EmailStr
from datetime import datetime


# Medicine Schemas

class MedicineBase(BaseModel):
    name: str
    dosage: str
    frequency: str
    reminder_time: str


class MedicineCreate(MedicineBase):
    pass


class MedicineUpdate(MedicineBase):
    pass


class MedicineResponse(MedicineBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# General Response Schema

class MessageResponse(BaseModel):
    message: str


# Reminder History Schema

class ReminderHistoryResponse(BaseModel):
    id: int
    medicine_id: int
    medicine_name: str
    dosage: str
    reminder_time: str
    triggered_at: datetime
    status: str

    model_config = ConfigDict(from_attributes=True)


# User Authentication Schemas

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str
