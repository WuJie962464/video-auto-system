from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, Any

class TaskBase(BaseModel):
    name: str
    group_name: Optional[str] = None
    execution_cycle: str
    crawl_rules: Dict[str, Any]
    clip_rules: Dict[str, Any]
    dubbing_rules: Dict[str, Any]
    publish_rules: Dict[str, Any]

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    name: Optional[str] = None
    group_name: Optional[str] = None
    status: Optional[str] = None
    execution_cycle: Optional[str] = None
    crawl_rules: Optional[Dict[str, Any]] = None
    clip_rules: Optional[Dict[str, Any]] = None
    dubbing_rules: Optional[Dict[str, Any]] = None
    publish_rules: Optional[Dict[str, Any]] = None

class Task(TaskBase):
    id: int
    status: str
    created_by: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
