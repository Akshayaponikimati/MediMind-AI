from sqlalchemy.orm import Session

from . import models
from .schemas import MedicineCreate, MedicineUpdate


def create_medicine(db: Session, medicine: MedicineCreate):
    db_medicine = models.Medicine(
        name=medicine.name,
        dosage=medicine.dosage,
        frequency=medicine.frequency,
        reminder_time=medicine.reminder_time
    )

    db.add(db_medicine)
    db.commit()
    db.refresh(db_medicine)

    return db_medicine


def get_medicines(db: Session):
    return db.query(models.Medicine).all()


def get_medicine(db: Session, medicine_id: int):
    return db.query(models.Medicine).filter(
        models.Medicine.id == medicine_id
    ).first()


def delete_medicine(db: Session, medicine_id: int):
    medicine = get_medicine(db, medicine_id)

    if medicine:
        db.delete(medicine)
        db.commit()

    return medicine


def update_medicine(
    db: Session,
    medicine_id: int,
    medicine: MedicineUpdate
):
    db_medicine = get_medicine(db, medicine_id)

    if db_medicine is None:
        return None

    db_medicine.name = medicine.name
    db_medicine.dosage = medicine.dosage
    db_medicine.frequency = medicine.frequency
    db_medicine.reminder_time = medicine.reminder_time

    db.commit()
    db.refresh(db_medicine)

    return db_medicine


def create_reminder_history(db: Session, medicine):
    history = models.ReminderHistory(
        medicine_id=medicine.id,
        medicine_name=medicine.name,
        dosage=medicine.dosage,
        reminder_time=medicine.reminder_time,
        status="Triggered"
    )

    db.add(history)
    db.commit()
    db.refresh(history)

    return history


def get_reminder_history(db: Session):
    return db.query(models.ReminderHistory).order_by(
        models.ReminderHistory.triggered_at.desc()
    ).all()
