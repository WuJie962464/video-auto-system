from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, Any, List

class ClipSegmentBase(BaseModel):
    start_time: int
    end_time: int
    type: str
    score: float
    metadata: Optional[Dict[str, Any]] = None

class ClipSegmentCreate(ClipSegmentBase):
    video_id: int

class ClipSegment(ClipSegmentBase):
    id: int
    video_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class VideoBase(BaseModel):
    resource_id: int
    title: str
    clip_rules: Dict[str, Any]
    metadata: Optional[Dict[str, Any]] = None

class VideoCreate(VideoBase):
    pass

class VideoUpdate(BaseModel):
    title: Optional[str] = None
    status: Optional[str] = None
    output_path: Optional[str] = None
    duration: Optional[int] = None
    resolution: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None

class Video(VideoBase):
    id: int
    status: str
    input_path: Optional[str] = None
    output_path: Optional[str] = None
    duration: Optional[int] = None
    resolution: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class VideoWithSegments(Video):
    segments: List[ClipSegment] = []
