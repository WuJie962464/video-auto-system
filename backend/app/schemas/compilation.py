from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, Any, List

class CompilationBase(BaseModel):
    video_id: int
    dubbing_id: int
    title: str
    metadata: Optional[Dict[str, Any]] = None

class CompilationCreate(CompilationBase):
    pass

class CompilationUpdate(BaseModel):
    title: Optional[str] = None
    status: Optional[str] = None
    output_path: Optional[str] = None
    duration: Optional[int] = None
    resolution: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None

class Compilation(CompilationBase):
    id: int
    status: str
    input_video_path: Optional[str] = None
    input_audio_path: Optional[str] = None
    output_path: Optional[str] = None
    duration: Optional[int] = None
    resolution: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class ComplianceCheckBase(BaseModel):
    compilation_id: int
    check_type: str
    metadata: Optional[Dict[str, Any]] = None

class ComplianceCheckCreate(ComplianceCheckBase):
    pass

class ComplianceCheckUpdate(BaseModel):
    status: Optional[str] = None
    result: Optional[Dict[str, Any]] = None
    metadata: Optional[Dict[str, Any]] = None

class ComplianceCheck(ComplianceCheckBase):
    id: int
    status: str
    result: Optional[Dict[str, Any]] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
