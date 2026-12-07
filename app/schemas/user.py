from typing import Optional
from datetime import datetime
from pydantic import BaseModel, EmailStr, ConfigDict
from app.models.user import UserRole, FitnessLevel

# --- Esquemas de perfil ---
class ProfileBase(BaseModel):
    FitnessLevel: FitnessLevel = FitnessLevel.BEGINNER
    goal: Optional[str] = None
    weight_kg: Optional[float] = None
    height_cm: Optional[float] = None
    injuries_or_notes: Optional[str] = None

class ProfileCreate(ProfileBase):
    pass

class ProfileResponse(ProfileBase):
    id: int
    user_id: int

    model_config = ConfigDict(from_attributes=True)

# --- Esquemas de Usuario ---
class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    role: Optional[UserRole] = UserRole.CLIENT

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    proile: Optional[ProfileResponse] = None

    model_config = ConfigDict(from_attributes=True)

# --- Esquemas de Token / Auth ---
class Token(BaseModel):
    acces_token: str
    token_type: str

class TokenData(BaseModel):
    user_id: Optional[int] = None