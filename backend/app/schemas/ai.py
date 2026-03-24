from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, Any, List

class AIScriptBase(BaseModel):
    video_id: int
    style: str
    metadata: Optional[Dict[str, Any]] = None

class AIScriptCreate(AIScriptBase):
    pass

class AIScriptUpdate(BaseModel):
    content: Optional[str] = None
    status: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None

class AIScript(AIScriptBase):
    id: int
    content: str
    status: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class AIDubbingBase(BaseModel):
    script_id: int
    voice_type: str
    speed: float = 1.0
    pitch: float = 1.0
    metadata: Optional[Dict[str, Any]] = None

class AIDubbingCreate(AIDubbingBase):
    pass

class AIDubbingUpdate(BaseModel):
    audio_path: Optional[str] = None
    status: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None

class AIDubbing(AIDubbingBase):
    id: int
    audio_path: Optional[str] = None
    status: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class SubtitleBase(BaseModel):
    dubbing_id: int
    content: str
    start_time: int
    end_time: int
    language: str = "zh"
    metadata: Optional[Dict[str, Any]] = None

class SubtitleCreate(SubtitleBase):
    pass

class SubtitleUpdate(BaseModel):
    content: Optional[str] = None
    start_time: Optional[int] = None
    end_time: Optional[int] = None
    language: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None

class Subtitle(SubtitleBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True
