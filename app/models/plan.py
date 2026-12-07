import enum
from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Enum, Text, Table
from sqlalchemy.orm import relationship
from app.db.base import Base


class PlanTier(str, enum.Enum):
    NORMAL = "normal"
    PREMIUM = "premium"


class PlanCategory(str, enum.Enum):
    ONLINE_COACHING = "asesoria_online"
    MEAL_PLAN = "plan_alimenticio"
    WORKOUT_ROUTINE = "rutina_entrenamiento"


class SubscriptionStatus(str, enum.Enum):
    ACTIVE = "active"
    EXPIRED = "expired"
    CANCELLED = "cancelled"


plan_exercises = Table(
    "plan_exercises",
    Base.metadata,
    Column("plan_id", Integer, ForeignKey("plans.id", ondelete="CASCADE"), primary_key=True),
    Column("exercise_id", Integer, ForeignKey("exercises.id", ondelete="CASCADE"), primary_key=True)
)


class Plan(Base):
    __tablename__ = "plans"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    tier = Column(Enum(PlanTier, name="plan_tier_enum"), default=PlanTier.NORMAL, nullable=False)
    category = Column(Enum(PlanCategory, name="plan_category_enum"), nullable=False)
    price = Column(Float, nullable=False)
    duration_days = Column(Integer, default=30)
    created_at = Column(DateTime, default=datetime.utcnow)

    exercises = relationship("Exercise", secondary=plan_exercises, back_populates="plans")
    subscriptions = relationship("Subscription", back_populates="plan")


class Exercise(Base):
    __tablename__ = "exercises"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    muscle_group = Column(String, nullable=False)
    video_url = Column(String, nullable=True)
    photo_url = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    plans = relationship("Plan", secondary=plan_exercises, back_populates="exercises")


class Subscription(Base):
    __tablename__ = "subscriptions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    plan_id = Column(Integer, ForeignKey("plans.id", ondelete="CASCADE"), nullable=False)
    
    status = Column(Enum(SubscriptionStatus, name="subscription_status_enum"), default=SubscriptionStatus.ACTIVE, nullable=False)
    start_date = Column(DateTime, default=datetime.utcnow)
    end_date = Column(DateTime, nullable=False)

    user = relationship("User", back_populates="subscriptions")
    plan = relationship("Plan", back_populates="subscriptions")