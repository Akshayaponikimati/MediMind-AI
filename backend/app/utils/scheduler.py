from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime

from ..database import SessionLocal
from .. import crud, models
from .voice import speak_reminder


scheduler = BackgroundScheduler()

reminded_medicines = set()


def check_medicine_reminders():
    db = SessionLocal()

    try:
        medicines = db.query(models.Medicine).all()

        current_time = datetime.now().strftime("%H:%M")
        current_date = datetime.now().strftime("%Y-%m-%d")

        for medicine in medicines:

            reminder_key = (medicine.id, current_date)

            if (
                medicine.reminder_time == current_time
                and reminder_key not in reminded_medicines
            ):
                print(f"Reminder triggered for {medicine.name}")

                speak_reminder(
                    medicine.name,
                    medicine.dosage
                )

                crud.create_reminder_history(db, medicine)

                reminded_medicines.add(reminder_key)

    finally:
        db.close()


def start_scheduler():
    if not scheduler.running:
        scheduler.add_job(
            check_medicine_reminders,
            trigger="interval",
            seconds=30,
            id="medicine_reminder_job",
            replace_existing=True
        )

        scheduler.start()


def stop_scheduler():
    if scheduler.running:
        scheduler.shutdown()
