from fastapi import APIRouter
from app.api.v1.endpoints import auth, users, plans, subscriptions

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["Auth"])
api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(plans.router, prefix="/plans", tags=["Plans & Exercises"])
api_router.include_router(subscriptions.router, prefix="/subscriptions", tags=["Subscriptions"])