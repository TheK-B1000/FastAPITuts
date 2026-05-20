"""
Users router — handles registration and user lookup.

Auth-protected endpoints come in Phase 2.
For now, this lets you create users and retrieve them.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User
from app.schemas import UserCreate, UserResponse

router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    """Register a new user.

    Phase 1: stores a dummy hash. Phase 2 will use bcrypt.
    """
    # Check for existing user
    if db.query(User).filter(User.email == user.email).first():
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered",
        )
    if db.query(User).filter(User.username == user.username).first():
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Username already taken",
        )

    new_user = User(
        username=user.username,
        email=user.email,
        hashed_password=f"FAKEHASH_{user.password}",  # Phase 2: bcrypt
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    """Look up a user by ID."""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User {user_id} not found",
        )
    return user


@router.get("/{user_id}/posts", name="user_posts")
def list_user_posts(user_id: int, db: Session = Depends(get_db)):
    """Stub: list a single author's posts.

    Named ``user_posts`` so ``url_for('user_posts', user_id=...)`` resolves
    in the home template. Replace this with an HTML page when you build the
    author-profile view.
    """
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User {user_id} not found",
        )
    return {"user_id": user_id, "posts": [p.id for p in user.posts]}


@router.get("/", response_model=list[UserResponse])
def list_users(
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db),
):
    """List all users with pagination."""
    return db.query(User).offset(skip).limit(limit).all()
