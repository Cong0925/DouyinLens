from sqlalchemy import Column, Integer, DateTime, ForeignKey, String, Float
from sqlalchemy.sql import func
from app.core.database import Base


class GenTask(Base):
    __tablename__ = "gen_tasks"

    id = Column(Integer, primary_key=True, index=True)
    prompt_id = Column(Integer, ForeignKey("prompts.id"), index=True)
    mode = Column(String(32))  # "ai_generate" or "script_only"
    status = Column(String(32), default="pending")  # pending, processing, completed, failed
    progress = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class GenResult(Base):
    __tablename__ = "gen_results"

    id = Column(Integer, primary_key=True, index=True)
    task_id = Column(Integer, ForeignKey("gen_tasks.id"), index=True)
    video_path = Column(String(1024))
    duration = Column(Float)
    status = Column(String(32))
    script_data = Column(String)  # JSON for script mode
    created_at = Column(DateTime(timezone=True), server_default=func.now())
