from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..dependencies import get_current_user
from .. import models, schemas

router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"]
)


@router.post("/")
def add_expense(
    data: schemas.ExpenseCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    expense = models.Expense(
        amount=data.amount,
        category=data.category,
        description=data.description,
        user_id=user.id
    )

    db.add(expense)
    db.commit()
    db.refresh(expense)

    return {
        "message": "Expense added successfully",
        "expense_id": expense.id,
        "amount": expense.amount,
        "category": expense.category
    }


@router.get("/")
def get_expenses(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return db.query(models.Expense).filter(
        models.Expense.user_id == user.id
    ).all()
