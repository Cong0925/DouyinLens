from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class AuthorBase(BaseModel):
    platform_uid: str
    nickname: str
    avatar_url: Optional[str] = None
    follower_count: int = 0


class AuthorCreate(AuthorBase):
    pass


class AuthorResponse(AuthorBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
