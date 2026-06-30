from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Float
from sqlalchemy.sql import func
from app.core.database import Base


class Video(Base):
    __tablename__ = "videos"

    id = Column(Integer, primary_key=True, index=True)
    author_id = Column(Integer, ForeignKey("authors.id"), index=True)
    douyin_id = Column(String(64), unique=True, index=True)
    video_url = Column(String(1024))
    cover_url = Column(String(1024))
    title = Column(String(512))
    description = Column(String(2048))
    duration = Column(Float)
    publish_time = Column(DateTime(timezone=True))
    like_count = Column(Integer, default=0)
    comment_count = Column(Integer, default=0)
    share_count = Column(Integer, default=0)
    collect_count = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
