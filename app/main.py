"""
Mission Control AI — FastAPI Application Entry Point

This is the file Uvicorn loads:
    uvicorn app.main:app --reload

It wires together:
  1. The FastAPI app instance
  2. Database table creation
  3. All routers (users, posts, auth)
  4. A health-check root endpoint
"""

from fastapi import FastAPI

from app.core.config import get_settings
from app.database import engine, Base
from app.routers import users, posts, auth

# ── Create all database tables on startup ─────────────────────────
Base.metadata.create_all(bind=engine)

# ── App instance ──────────────────────────────────────────────────
settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description=(
        "🚀 Mission Control AI — a FastAPI backend for managing users, "
        "mission logs, authentication, and more. Built as a learning project "
        "following Corey Schafer's FastAPI course."
    ),
    docs_url="/docs",      # Swagger UI
    redoc_url="/redoc",    # ReDoc
)

# ── Register routers ─────────────────────────────────────────────
app.include_router(users.router)
app.include_router(posts.router)
app.include_router(auth.router)


# ── Root health check ────────────────────────────────────────────
@app.get("/", tags=["Health"])
def root():
    """Landing endpoint — confirms the API is alive."""
    return {
        "app": settings.app_name,
        "version": settings.app_version,
        "status": "🟢 operational",
        "docs": "/docs",
    }
