"""
Auth router — login, token generation, protected routes.

Stubbed out for Phase 1. You'll build this during the Auth section.
"""

from fastapi import APIRouter

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@router.get("/status")
def auth_status():
    """Health check for the auth module. Replace with real login in Phase 2."""
    return {"status": "auth module loaded", "phase": 1}
