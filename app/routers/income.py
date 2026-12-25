from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..dependencies import get_current_user
from .. import models, schemas

router = APIRouter(
    prefix="/income",
    tags=["Income"]
)


@router.post("/")
def add_income(
    data: schemas.IncomeCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    income = models.Income(
        amount=data.amount,
        source=data.source,
        user_id=user.id
    )

    db.add(income)
    db.commit()
    db.refresh(income)

    return {
        "message": "Income added successfully",
        "income_id": income.id,
        "amount": income.amount,
        "source": income.source
    }


@router.get("/")
def get_income(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return db.query(models.Income).filter(
        models.Income.user_id == user.id
    ).all()
