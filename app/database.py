"""
Database engine and session factory.

Uses SQLAlchemy with the URL from config.py.
The `get_db` dependency yields a session per request and auto-closes it.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from app.core.config import get_settings

settings = get_settings()

engine = create_engine(
    settings.database_url,
    connect_args={"check_same_thread": False},  # SQLite only
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """FastAPI dependency — gives each request its own DB session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
