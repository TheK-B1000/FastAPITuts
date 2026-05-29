"""
SQLAlchemy ORM models — these define the actual database tables.

Models ≠ Schemas:
  - models.py  → tells the database what columns to create (ORM layer)
  - schemas.py → tells the API what shape the JSON should be (Pydantic layer)
"""

from __future__ import annotations

from datetime import UTC, datetime

from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class User(Base):
    """A registered user of Mission Control."""

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    # Path/URL to the user's profile picture. Nullable so existing flows that
    # create users without an avatar still work; the template falls back to a
    # default image when this is empty.
    image_path = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationship: one user → many posts
    posts = relationship("Post", back_populates="author")


class Post(Base):
    """A mission log / post created by a user."""

    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)
    published = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Foreign key back to the user who wrote this
    author_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    author = relationship("User", back_populates="posts")
