# 🚀 Mission Control AI

A FastAPI backend for managing users, mission logs, and authentication.  
Built as a learning project following **Corey Schafer's FastAPI course**.

## Quick Start

```bash
# 1. Create virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the server
uvicorn app.main:app --reload

# 4. Open the docs
# Swagger UI:  http://127.0.0.1:8000/docs
# ReDoc:       http://127.0.0.1:8000/redoc
```

## Run Tests

```bash
pytest app/tests/ -v
```

## Project Structure

```
app/
├── main.py          # FastAPI app entry point
├── database.py      # SQLAlchemy engine + session
├── models.py        # ORM models (DB tables)
├── schemas.py       # Pydantic schemas (API contracts)
├── core/
│   ├── config.py    # Settings from .env
│   └── security.py  # Auth utilities (Phase 2)
├── routers/
│   ├── users.py     # User CRUD endpoints
│   ├── posts.py     # Post CRUD endpoints
│   └── auth.py      # Login/JWT (Phase 2)
└── tests/
    └── test_main.py # Pytest suite
```

## Phases

| Phase | Focus | Status |
|-------|-------|--------|
| 1 | FastAPI foundations, CRUD, Swagger | ✅ Current |
| 2 | JWT auth, password hashing, protected routes | 🔜 Next |
| 3 | File uploads, Docker, deployment | 📋 Planned |

## Learning Method

> Watch 20–40 min → Pause → Rebuild from memory → Review → Improve → Commit
