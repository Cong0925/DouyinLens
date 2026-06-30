from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class VideoBase(BaseModel):
    douyin_id: str
    video_url: str
    cover_url: Optional[str] = None
    title: Optional[str] = None
    description: Optional[str] = None
    duration: Optional[float] = None
    publish_time: Optional[datetime] = None


class VideoCreate(VideoBase):
    author_id: int


class VideoResponse(VideoBase):
    id: int
    author_id: int
    like_count: int
    comment_count: int
    share_count: int
    collect_count: int
    created_at: datetime

    class Config:
        from_attributes = True
