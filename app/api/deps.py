from typing import Generator
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.core.config import settings
from app.models.user import User, UserRole
from app.schemas.user import TokenData

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl=f"{settings.API_V1_STR}/auth/login"
)


def get_db() -> Generator:
    """Provee una sesión de base de datos limpia para cada request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_current_user(
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme)
) -> User:
    """Extrae el token del header, lo valida y recupera el usuario correspondiente."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="No se pudieron validar las credenciales de acceso",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception
        token_data = TokenData(user_id=int(user_id))
    except (JWTError, ValueError):
        raise credentials_exception

    user = db.query(User).filter(User.id == token_data.user_id).first()
    if not user:
        raise credentials_exception
    if not user.is_active:
        raise HTTPException(status_code=400, detail="Usuario inactivo")
    return user


def get_current_trainer_or_admin(
    current_user: User = Depends(get_current_user)
) -> User:
    """Permite el acceso solo a entrenadores o administradores."""
    if current_user.role not in [UserRole.TRAINER, UserRole.ADMIN]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No tienes permisos suficientes. Se requiere rol de Entrenador o Administrador."
        )
    return current_user

from datetime import datetime, timezone
from app.models.plan import Subscription, SubscriptionStatus


def get_current_subscriber_or_staff(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> User:
    """Permite acceso a entrenadores/admins o clientes con al menos una suscripción activa vigente."""
    if current_user.role in [UserRole.TRAINER, UserRole.ADMIN]:
        return current_user

    now = datetime.now(timezone.utc).replace(tzinfo=None)
    active_sub = (
        db.query(Subscription)
        .filter(
            Subscription.user_id == current_user.id,
            Subscription.status == SubscriptionStatus.ACTIVE,
            Subscription.end_date > now
        )
        .first()
    )
    if not active_sub:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Necesitas una suscripción activa para acceder a este contenido."
        )
    return current_user