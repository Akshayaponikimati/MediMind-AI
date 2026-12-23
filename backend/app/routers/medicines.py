from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..utils.voice import speak_reminder
from ..dependencies import get_current_user
from .. import crud, models
from ..database import get_db
from ..schemas import (
    MedicineCreate,
    MedicineResponse,
    MessageResponse,
    MedicineUpdate
)


router = APIRouter(
    prefix="/medicines",
    tags=["Medicines"]
)


@router.post("/", response_model=MedicineResponse)
def add_medicine(
    medicine: MedicineCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return crud.create_medicine(
        db,
        medicine,
        current_user.id
    )


@router.get("/", response_model=list[MedicineResponse])
def get_all_medicines(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return crud.get_medicines(
        db,
        current_user.id
    )


@router.get(
    "/{medicine_id}",
    response_model=MedicineResponse,
    responses={404: {"description": "Medicine not found"}}
)
def get_single_medicine(
    medicine_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    medicine = crud.get_medicine(
        db,
        medicine_id,
        current_user.id
    )

    if medicine is None:
        raise HTTPException(
            status_code=404,
            detail="Medicine not found"
        )

    return medicine


@router.delete(
    "/{medicine_id}",
    response_model=MessageResponse,
    responses={404: {"description": "Medicine not found"}}
)
def remove_medicine(
    medicine_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    medicine = crud.delete_medicine(
        db,
        medicine_id,
        current_user.id
    )

    if medicine is None:
        raise HTTPException(
            status_code=404,
            detail="Medicine not found"
        )

    return {
        "message": "Medicine deleted successfully"
    }


@router.put(
    "/{medicine_id}",
    response_model=MedicineResponse,
    responses={404: {"description": "Medicine not found"}}
)
def update_existing_medicine(
    medicine_id: int,
    medicine: MedicineUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    updated_medicine = crud.update_medicine(
        db,
        medicine_id,
        medicine,
        current_user.id
    )

    if updated_medicine is None:
        raise HTTPException(
            status_code=404,
            detail="Medicine not found"
        )

    return updated_medicine


@router.post("/{medicine_id}/remind")
def trigger_voice_reminder(
    medicine_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    medicine = crud.get_medicine(
        db,
        medicine_id,
        current_user.id
    )

    if medicine is None:
        raise HTTPException(
            status_code=404,
            detail="Medicine not found"
        )

    message = speak_reminder(
        medicine.name,
        medicine.dosage
    )

    return {
        "message": "Voice reminder triggered successfully",
        "reminder": message
    }
