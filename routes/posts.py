from typing import Annotated
from sqlalchemy import select
from sqlalchemy.orm import Session

from fastapi import APIRouter, HTTPException, Depends
import models

from db.database import get_db

from schema import PostResponse, PostCreate, PostUpdate


router = APIRouter()


@router.post("/api/posts", response_model=PostResponse)
def create_post(post: PostCreate, db: Annotated[Session, Depends(get_db)]):
    user = db.get(models.User, post.user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    new_post = models.Post(title=post.title, content=post.content, user_id=post.user_id)
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


@router.get("/api/posts", response_model=list[PostResponse])
def get_posts(db: Annotated[Session, Depends(get_db)]):
    posts = db.execute(select(models.Post)).scalars().all()
    return posts


@router.get("/api/posts/{post_id}", response_model=PostResponse)
def get_post(post_id: int, db: Annotated[Session, Depends(get_db)]):
    post = db.get(models.Post, post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post


@router.patch("/api/posts/{post_id}", response_model=PostResponse)
def update_post(
    post_id: int, post_data: PostUpdate, db: Annotated[Session, Depends(get_db)]
):
    post = db.get(models.Post, post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    update_data = post_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(post, key, value)

    db.commit()
    db.refresh(post)
    return post


@router.delete("/api/posts/{post_id}")
def delete_post(post_id: int, db: Annotated[Session, Depends(get_db)]):
    post = db.get(models.Post, post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    db.delete(post)
    db.commit()
    return {"detail": "Post deleted successfully"}
