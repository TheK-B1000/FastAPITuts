"""
Pydantic schemas — the API contract layer.

These define what data the API accepts (request bodies) and returns (responses).
They are NOT the database models. Think of them as the "shape of the JSON."

Naming convention:
  - FooBase     → shared fields
  - FooCreate   → fields needed to create a new Foo
  - FooResponse → fields returned to the client (hides sensitive data)
"""

from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional


# ── User schemas ──────────────────────────────────────────────────

class UserBase(BaseModel):
    username: str
    email: EmailStr


class UserCreate(UserBase):
    """What the client sends to register a new user."""
    password: str


class UserResponse(UserBase):
    """What the API sends back — notice: no password field."""
    id: int
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}


# ── Post schemas ──────────────────────────────────────────────────

class PostBase(BaseModel):
    # ``min_length=1`` rejects empty strings; ``max_length=200`` matches the
    # ``maxlength`` on the title input in post_edit.html.
    title: str = Field(min_length=1, max_length=200)
    content: str = Field(min_length=1)
    published: bool = True


class PostCreate(PostBase):
    """What the client sends to create a new post."""
    pass


class PostUpdate(BaseModel):
    """Partial update — every field is optional, but if you DO send a value
    for title/content it must be non-empty."""
    title: Optional[str] = Field(default=None, min_length=1, max_length=200)
    content: Optional[str] = Field(default=None, min_length=1)
    published: Optional[bool] = None


class PostResponse(PostBase):
    """What the API sends back — includes the auto-generated fields."""
    id: int
    created_at: datetime
    author_id: int

    model_config = {"from_attributes": True}
