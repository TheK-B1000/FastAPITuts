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

from pathlib import Path

from fastapi import Depends, FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.database import Base, engine, get_db
from app.models import Post
from app.routers import auth, posts, users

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

# ── Jinja2 templates & static files ──────────────────────────────
# Paths are resolved relative to this file so uvicorn works from any CWD.
BASE_DIR = Path(__file__).parent
TEMPLATES_DIR = BASE_DIR / "templates"
STATIC_DIR = BASE_DIR / "static"

templates = Jinja2Templates(directory=str(TEMPLATES_DIR))
# `name="static"` is what makes `url_for('static', path=...)` work in templates.
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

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


# ── HTML pages ───────────────────────────────────────────────────
DEFAULT_PAGE_SIZE = 10


@app.get("/home", response_class=HTMLResponse, tags=["Pages"], name="home")
def home_page(request: Request, db: Session = Depends(get_db)):
    """Render the blog home page with the first page of posts.

    Passes ``limit`` and ``has_more`` so the template's pagination JS has the
    state it needs without inlining Jinja expressions inside <script>.
    """
    total = db.query(Post).count()
    posts = db.query(Post).limit(DEFAULT_PAGE_SIZE).all()
    has_more = total > len(posts)
    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={
            "posts": posts,
            "limit": DEFAULT_PAGE_SIZE,
            "has_more": has_more,
            "title": "Home",
        },
    )


# ── Page stubs ───────────────────────────────────────────────────
# These exist so `url_for(...)` calls in layout.html resolve. Swap each one
# for a real Jinja template + DB-backed handler as you build out each page.
@app.get("/login", response_class=HTMLResponse, tags=["Pages"], name="login_page")
def login_page():
    return "<h1>Login page — coming soon</h1>"


@app.get("/register", response_class=HTMLResponse, tags=["Pages"], name="register_page")
def register_page():
    return "<h1>Register page — coming soon</h1>"


@app.get("/account", response_class=HTMLResponse, tags=["Pages"], name="account_page")
def account_page():
    return "<h1>Account page — coming soon</h1>"
