from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api import deps
from app.models.user import User
from app.models.plan import Plan, Exercise
from app.schemas.plan import (
    PlanCreate,
    PlanResponse,
    ExerciseCreate,
    ExerciseResponse
)

router = APIRouter()


# --- Endpoints de Ejercicios (Multimedia) ---
@router.post("/exercises", response_model=ExerciseResponse, status_code=status.HTTP_201_CREATED)
def create_exercise(
    exercise_in: ExerciseCreate,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_trainer_or_admin)
):
    """Permite al entrenador registrar un ejercicio con sus enlaces de video y foto."""
    exercise = Exercise(**exercise_in.model_dump())
    db.add(exercise)
    db.commit()
    db.refresh(exercise)
    return exercise


@router.get("/exercises", response_model=List[ExerciseResponse])
def list_exercises(
    muscle_group: Optional[str] = None,
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_subscriber_or_staff)
):
    """Lista los ejercicios disponibles, con filtro opcional por grupo muscular."""
    query = db.query(Exercise)
    if muscle_group:
        query = query.filter(Exercise.muscle_group.ilike(f"%{muscle_group}%"))
    return query.offset(skip).limit(limit).all()


# --- Endpoints de Planes Mensuales ---
@router.post("/", response_model=PlanResponse, status_code=status.HTTP_201_CREATED)
def create_plan(
    plan_in: PlanCreate,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_trainer_or_admin)
):
    """Crea un plan mensual (rutina, dieta o asesoría) y asocia los ejercicios elegidos."""
    plan_data = plan_in.model_dump(exclude={"exercise_ids"})
    plan = Plan(**plan_data)

    if plan_in.exercise_ids:
        exercises = db.query(Exercise).filter(Exercise.id.in_(plan_in.exercise_ids)).all()
        plan.exercises = exercises

    db.add(plan)
    db.commit()
    db.refresh(plan)
    return plan


@router.get("/", response_model=List[PlanResponse])
def list_plans(
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(deps.get_db)
):
    """Endpoint público para que los clientes exploren los planes disponibles."""
    return db.query(Plan).offset(skip).limit(limit).all()