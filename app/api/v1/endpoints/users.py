from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api import deps
from app.models.user import User, Profile
from app.schemas.user import UserResponse, ProfileCreate, ProfileResponse

router = APIRouter()


@router.get("/me", response_model=UserResponse)
def read_user_me(current_user: User = Depends(deps.get_current_user)):
    """Obtiene los datos y el perfil físico del usuario autenticado."""
    return current_user


@router.put("/me/profile", response_model=ProfileResponse)
def update_user_profile(
    profile_in: ProfileCreate,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user)
):
    """Permite al cliente llenar o actualizar su evaluación física inicial."""
    profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
    if not profile:
        profile = Profile(user_id=current_user.id)
        db.add(profile)

    profile.fitness_level = profile_in.fitness_level
    profile.goal = profile_in.goal
    profile.weight_kg = profile_in.weight_kg
    profile.height_cm = profile_in.height_cm
    profile.injuries_or_notes = profile_in.injuries_or_notes

    db.commit()
    db.refresh(profile)
    return profile