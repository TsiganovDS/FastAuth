from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Строка подключения
DATABASE_URL = "postgresql://postgres:1234@localhost:5432/FastAuth"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db() -> SessionLocal:
    """Dependency для внедрения сессии БД в маршруты."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
