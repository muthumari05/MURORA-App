from pydantic import BaseModel
from typing import Optional


class UserCreate(BaseModel):
    username: str
    email: str
    password: str


class UserLogin(BaseModel):
    email: str
    password: str


class IncomeCreate(BaseModel):
    amount: float
    source: str


class ExpenseCreate(BaseModel):
    amount: float
    category: str
    description: Optional[str] = None


class GoalCreate(BaseModel):
    title: str
    target_amount: float


class GoalUpdate(BaseModel):
    saved_amount: float
