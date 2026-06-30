from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, Any


class AnalysisResponse(BaseModel):
    id: int
    video_id: int
    visual_data: Optional[Dict[str, Any]] = None
    text_data: Optional[Dict[str, Any]] = None
    audio_data: Optional[Dict[str, Any]] = None
    extra_data: Optional[Dict[str, Any]] = None
    summary: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
