from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models, schemas, auth as security

router = APIRouter(tags=["Authentication"])


@router.post("/signup")
def signup(data: schemas.UserCreate, db: Session = Depends(get_db)):

    existing = db.query(models.User).filter(
        (models.User.email == data.email) |
        (models.User.username == data.username)
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Email or username already exists"
        )

    user = models.User(
        username=data.username,
        email=data.email,
        hashed_password=security.hash_password(data.password)
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return {"message": "Account created successfully"}


@router.post("/login")
def login(data: schemas.UserLogin, db: Session = Depends(get_db)):

    user = db.query(models.User).filter(
        models.User.email == data.email
    ).first()

    if not user or not security.verify_password(
        data.password, user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    token = security.create_access_token(
        {"sub": user.email}
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }
