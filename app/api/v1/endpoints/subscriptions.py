from typing import List
from datetime import datetime, timedelta, timezone
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api import deps
from app.models.user import User
from app.models.plan import Plan, Subscription, SubscriptionStatus
from app.schemas.plan import SubscriptionCreate, SubscriptionResponse

router = APIRouter()


@router.post("/", response_model=SubscriptionResponse, status_code=status.HTTP_201_CREATED)
def subscribe_to_plan(
    sub_in: SubscriptionCreate,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user)
):
    """Suscribe al usuario autenticado a un plan y calcula su fecha de expiración."""
    plan = db.query(Plan).filter(Plan.id == sub_in.plan_id).first()
    if not plan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="El plan seleccionado no existe."
        )

    now = datetime.now(timezone.utc).replace(tzinfo=None)

    # Verificar si ya tiene una suscripción activa al mismo plan
    active_sub = (
        db.query(Subscription)
        .filter(
            Subscription.user_id == current_user.id,
            Subscription.plan_id == plan.id,
            Subscription.status == SubscriptionStatus.ACTIVE,
            Subscription.end_date > now
        )
        .first()
    )
    if active_sub:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Ya cuentas con una suscripción activa vigente para este plan."
        )

    end_date = now + timedelta(days=plan.duration_days)

    subscription = Subscription(
        user_id=current_user.id,
        plan_id=plan.id,
        status=SubscriptionStatus.ACTIVE,
        start_date=now,
        end_date=end_date
    )

    db.add(subscription)
    db.commit()
    db.refresh(subscription)
    return subscription


@router.get("/me", response_model=List[SubscriptionResponse])
def get_my_subscriptions(
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user)
):
    """Lista todas las suscripciones (activas e historial) del usuario autenticado."""
    now = datetime.now(timezone.utc).replace(tzinfo=None)
    subs = db.query(Subscription).filter(Subscription.user_id == current_user.id).all()

    updated = False
    for sub in subs:
        if sub.status == SubscriptionStatus.ACTIVE and sub.end_date <= now:
            sub.status = SubscriptionStatus.EXPIRED
            updated = True
    if updated:
        db.commit()

    return subs


@router.patch("/{subscription_id}/cancel", response_model=SubscriptionResponse)
def cancel_subscription(
    subscription_id: int,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user)
):
    """Permite al usuario cancelar una suscripción activa."""
    sub = (
        db.query(Subscription)
        .filter(
            Subscription.id == subscription_id,
            Subscription.user_id == current_user.id
        )
        .first()
    )
    if not sub:
        raise HTTPException(status_code=404, detail="Suscripción no encontrada.")

    if sub.status != SubscriptionStatus.ACTIVE:
        raise HTTPException(status_code=400, detail="Solo se pueden cancelar suscripciones activas.")

    sub.status = SubscriptionStatus.CANCELLED
    db.commit()
    db.refresh(sub)
    return sub