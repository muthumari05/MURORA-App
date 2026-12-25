from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..dependencies import get_current_user
from .. import models, schemas

router = APIRouter(
    prefix="/goals",
    tags=["Goals"]
)


@router.post("/")
def create_goal(
    data: schemas.GoalCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    goal = models.Goal(
        title=data.title,
        target_amount=data.target_amount,
        user_id=user.id
    )

    db.add(goal)
    db.commit()
    db.refresh(goal)

    return {
        "message": "Savings goal created successfully",
        "goal_id": goal.id
    }


@router.get("/")
def get_goals(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return db.query(models.Goal).filter(
        models.Goal.user_id == user.id
    ).all()


@router.put("/{goal_id}")
def update_goal(
    goal_id: int,
    data: schemas.GoalUpdate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    goal = db.query(models.Goal).filter(
        models.Goal.id == goal_id,
        models.Goal.user_id == user.id
    ).first()

    if not goal:
        raise HTTPException(status_code=404, detail="Goal not found")

    goal.saved_amount = data.saved_amount
    db.commit()
    db.refresh(goal)

    return {"message": "Goal updated successfully"}
