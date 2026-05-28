"""
Posts router — full CRUD for mission logs.

Demonstrates:
  - GET with query parameters (skip, limit, search)
  - POST with request body validation
  - PUT with partial updates
  - DELETE with proper status codes
"""

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from typing import Optional

from app.database import get_db
from app.models import Post
from app.schemas import PostCreate, PostUpdate, PostResponse

router = APIRouter(
    prefix="/posts",
    tags=["Posts"],
)


@router.get("/", response_model=list[PostResponse])
def list_posts(
    skip: int = 0,
    limit: int = 20,
    search: Optional[str] = Query(default=None, description="Search post titles"),
    db: Session = Depends(get_db),
):
    """List posts with optional search and pagination.

    Query params:
      - skip:   offset for pagination (default 0)
      - limit:  max results per page (default 20)
      - search: filter by title substring
    """
    query = db.query(Post)
    if search:
        query = query.filter(Post.title.contains(search))
    return query.offset(skip).limit(limit).all()


@router.get("/{post_id}", response_model=PostResponse)
def get_post(post_id: int, db: Session = Depends(get_db)):
    """Get a single post by ID (JSON API).

    For the HTML page, see ``post_page`` in main.py at ``/blog/{post_id}``.
    """
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Post {post_id} not found",
        )
    return post


@router.post("/", response_model=PostResponse, status_code=status.HTTP_201_CREATED)
def create_post(post: PostCreate, db: Session = Depends(get_db)):
    """Create a new post.

    Phase 2: author_id will come from the authenticated user.
    For now, hardcode author_id=1 so the endpoint works.
    """
    new_post = Post(
        **post.model_dump(),
        author_id=1,  # Phase 2: replace with current_user.id
    )
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


@router.put("/{post_id}", response_model=PostResponse)
def update_post(
    post_id: int,
    post_update: PostUpdate,
    db: Session = Depends(get_db),
):
    """Update a post — only sends the fields you want to change."""
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Post {post_id} not found",
        )

    update_data = post_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(post, field, value)

    db.commit()
    db.refresh(post)
    return post


@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(post_id: int, db: Session = Depends(get_db)):
    """Delete a post permanently."""
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Post {post_id} not found",
        )
    db.delete(post)
    db.commit()
