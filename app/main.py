from fastapi import FastAPI
from app.core.config import settings
from app.db.session import engine
from app.db.base import Base
import app.models  # Importante para que Base reconozca las clases

# Crea automáticamente las tablas en Supabase si no existen
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "online",
        "service": settings.PROJECT_NAME,
        "database": "Supabase (PostgreSQL)"
    }