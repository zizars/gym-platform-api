from typing import List, Optional
from datetime import datetime
from pydantic import BaseModel, ConfigDict
from app.models.plan import PlanTier, PlanCategory, SubscriptionStatus


# --- Esquemas de Ejercicios ---
class ExerciseBase(BaseModel):
    title: str
    description: Optional[str] = None
    muscle_group: str
    video_url: Optional[str] = None
    photo_url: Optional[str] = None


class ExerciseCreate(ExerciseBase):
    pass


class ExerciseResponse(ExerciseBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# --- Esquemas de Planes ---
class PlanBase(BaseModel):
    name: str
    description: Optional[str] = None
    tier: PlanTier = PlanTier.NORMAL
    category: PlanCategory
    price: float
    duration_days: int = 30


class PlanCreate(PlanBase):
    exercise_ids: Optional[List[int]] = []


class PlanResponse(PlanBase):
    id: int
    created_at: datetime
    exercises: List[ExerciseResponse] = []

    model_config = ConfigDict(from_attributes=True)


# --- Esquemas de Suscripciones ---
class SubscriptionCreate(BaseModel):
    plan_id: int


class SubscriptionResponse(BaseModel):
    id: int
    user_id: int
    plan_id: int
    status: SubscriptionStatus
    start_date: datetime
    end_date: datetime
    plan: Optional[PlanResponse] = None

    model_config = ConfigDict(from_attributes=True)