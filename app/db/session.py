
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

# En PostgreSQL / Supabase no se requiere el argumento check_same_thread de SQLite
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True  # Verifica que la conexión a Supabase siga viva antes de usarla
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    """Generador de sesiones de base de datos para inyección de dependencias."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()