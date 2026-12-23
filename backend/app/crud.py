from sqlalchemy.orm import Session

from . import models
from .schemas import MedicineCreate, MedicineUpdate
from .utils.security import hash_password


# Medicine Operations

def create_medicine(db: Session, medicine: MedicineCreate, user_id: int):
    db_medicine = models.Medicine(
        name=medicine.name,
        dosage=medicine.dosage,
        frequency=medicine.frequency,
        reminder_time=medicine.reminder_time,
        user_id=user_id
    )

    db.add(db_medicine)
    db.commit()
    db.refresh(db_medicine)

    return db_medicine


def get_medicines(db: Session, user_id: int):
    return db.query(models.Medicine).filter(
        models.Medicine.user_id == user_id
    ).all()


def get_medicine(db: Session, medicine_id: int, user_id: int):
    return db.query(models.Medicine).filter(
        models.Medicine.id == medicine_id,
        models.Medicine.user_id == user_id
    ).first()


def delete_medicine(db: Session, medicine_id: int, user_id: int):
    medicine = get_medicine(db, medicine_id, user_id)

    if medicine:
        db.delete(medicine)
        db.commit()

    return medicine


def update_medicine(
    db: Session,
    medicine_id: int,
    medicine: MedicineUpdate,
    user_id: int
):
    db_medicine = get_medicine(db, medicine_id, user_id)

    if db_medicine is None:
        return None

    db_medicine.name = medicine.name
    db_medicine.dosage = medicine.dosage
    db_medicine.frequency = medicine.frequency
    db_medicine.reminder_time = medicine.reminder_time

    db.commit()
    db.refresh(db_medicine)

    return db_medicine


# Reminder History Operations

def create_reminder_history(db: Session, medicine):
    history = models.ReminderHistory(
        medicine_id=medicine.id,
        medicine_name=medicine.name,
        dosage=medicine.dosage,
        reminder_time=medicine.reminder_time,
        user_id=medicine.user_id,
        status="Triggered"
    )

    db.add(history)
    db.commit()
    db.refresh(history)

    return history


def get_reminder_history(db: Session, user_id: int):
    return db.query(models.ReminderHistory).filter(
        models.ReminderHistory.user_id == user_id
    ).order_by(
        models.ReminderHistory.triggered_at.desc()
    ).all()


# User Authentication Operations

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(
        models.User.email == email
    ).first()


def create_user(db: Session, user):
    hashed_password = hash_password(user.password)

    db_user = models.User(
        name=user.name,
        email=user.email,
        hashed_password=hashed_password
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user
