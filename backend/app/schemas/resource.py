from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, Any

class ResourceBase(BaseModel):
    title: str
    url: str
    type: Optional[str] = None
    source: Optional[str] = None
    status: Optional[str] = "pending"
    metadata: Optional[Dict[str, Any]] = None

class ResourceCreate(ResourceBase):
    pass

class ResourceUpdate(BaseModel):
    title: Optional[str] = None
    status: Optional[str] = None
    file_path: Optional[str] = None
    file_size: Optional[int] = None
    resolution: Optional[str] = None
    duration: Optional[int] = None
    md5_hash: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None

class Resource(ResourceBase):
    id: int
    file_path: Optional[str] = None
    file_size: Optional[int] = None
    resolution: Optional[str] = None
    duration: Optional[int] = None
    md5_hash: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class ResourceSiteBase(BaseModel):
    name: str
    url: str
    type: str
    crawl_rules: Dict[str, Any]
    is_active: Optional[bool] = True

class ResourceSiteCreate(ResourceSiteBase):
    pass

class ResourceSiteUpdate(BaseModel):
    name: Optional[str] = None
    url: Optional[str] = None
    type: Optional[str] = None
    crawl_rules: Optional[Dict[str, Any]] = None
    is_active: Optional[bool] = None

class ResourceSite(ResourceSiteBase):
    id: int
    last_check_time: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
