from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from .. import crud
from ..database import get_db
from ..schemas import ReminderHistoryResponse


router = APIRouter(
    prefix="/history",
    tags=["Reminder History"]
)


@router.get("/", response_model=list[ReminderHistoryResponse])
def get_all_reminder_history(
    db: Session = Depends(get_db)
):
    return crud.get_reminder_history(db)
