from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..dependencies import get_current_user
from .. import models

router = APIRouter(
    prefix="/profile",
    tags=["Profile"]
)


@router.get("/")
def get_profile(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    profile = db.query(models.Profile).filter(
        models.Profile.user_id == user.id
    ).first()

    if not profile:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )

    return profile


@router.put("/")
def update_profile(
    full_name: str,
    language: str = "English",
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    profile = db.query(models.Profile).filter(
        models.Profile.user_id == user.id
    ).first()

    if not profile:
        profile = models.Profile(
            user_id=user.id,
            full_name=full_name,
            language=language
        )
        db.add(profile)
    else:
        profile.full_name = full_name
        profile.language = language

    db.commit()
    db.refresh(profile)

    return {
        "message": "Profile updated successfully"
    }
