from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class PromptBase(BaseModel):
    kling_prompt: str
    negative_prompt: Optional[str] = None
    style_preset: Optional[str] = None


class PromptCreate(PromptBase):
    analysis_id: int


class PromptResponse(PromptBase):
    id: int
    analysis_id: int
    version: int
    is_active: int
    created_at: datetime

    class Config:
        from_attributes = True


class PromptGenerateRequest(BaseModel):
    video_id: int
    style: Optional[str] = "default"
