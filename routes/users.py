from fastapi import APIRouter, HTTPException, Depends
from schema import PostResponse
from typing import Annotated
from sqlalchemy import select
from sqlalchemy.orm import Session

from schema import UserResponse
import models
from db.database import get_db
from schema import UserCreate

router = APIRouter()


@router.post("/api/users", response_model=UserResponse)
def create_user(user: UserCreate, db: Annotated[Session, Depends(get_db)]):
    result = db.execute(
        select(models.User).where(models.User.email == user.email)
    ).first()
    if result:
        raise HTTPException(status_code=400, detail="Email already registered")
    new_user = models.User(username=user.username, email=user.email)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@router.get("/api/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Annotated[Session, Depends(get_db)]):
    user = db.get(models.User, user_id)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.get("/api/users/{user_id}/posts", response_model=list[PostResponse])
def get_user_posts(user_id: int, db: Annotated[Session, Depends(get_db)]):
    result = (
        db.execute(select(models.Post).where(models.Post.user_id == user_id))
        .scalars()
        .all()
    )
    return result
