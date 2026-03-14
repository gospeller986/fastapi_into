from typing import Optional
from pydantic import BaseModel, EmailStr, Field, ConfigDict
from datetime import datetime


class UserBase(BaseModel):
    username: str = Field(min_length=3, max_length=50, example="johndoe")
    email: EmailStr = Field(min_length=5, max_length=100, example="johndoe@example.com")


class UserCreate(UserBase):
    pass


class UserResponse(UserBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    image_file: Optional[str] = None
    image_path: str


class PostBase(BaseModel):
    title: str = Field(min_length=1, max_length=100, example="My First Post")
    content: str = Field(min_length=1, example="This is the content of my first post.")


class PostCreate(PostBase):
    user_id: int


class PostUpdate(BaseModel):
    title: Optional[str] = Field(
        default=None, min_length=1, max_length=100, example="Updated Title"
    )
    content: Optional[str] = Field(
        default=None, min_length=1, example="Updated content of the post."
    )


class PostResponse(PostBase):
    id: int
    user_id: int
    date_posted: datetime
    author: UserResponse

    model_config = ConfigDict(from_attributes=True)
