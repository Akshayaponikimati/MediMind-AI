from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from .. import crud, models
from ..dependencies import get_current_user
from ..schemas import ReminderHistoryResponse


router = APIRouter(
    prefix="/history",
    tags=["Reminder History"]
)


@router.get("/", response_model=list[ReminderHistoryResponse])
def get_history(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return crud.get_reminder_history(
        db,
        current_user.id
    )
