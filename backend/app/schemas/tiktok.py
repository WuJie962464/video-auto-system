from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, Any, List

class TikTokAccountBase(BaseModel):
    nickname: Optional[str] = None
    username: Optional[str] = None
    avatar_url: Optional[str] = None
    access_token: Optional[str] = None
    refresh_token: Optional[str] = None
    expires_at: Optional[datetime] = None
    group_name: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None

class TikTokAccountCreate(TikTokAccountBase):
    access_token: str
    refresh_token: str
    expires_at: datetime

class TikTokAccountUpdate(BaseModel):
    nickname: Optional[str] = None
    username: Optional[str] = None
    avatar_url: Optional[str] = None
    access_token: Optional[str] = None
    refresh_token: Optional[str] = None
    expires_at: Optional[datetime] = None
    status: Optional[str] = None
    group_name: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = None

class TikTokAccount(TikTokAccountBase):
    id: int
    user_id: int
    status: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class TikTokPostBase(BaseModel):
    account_id: int
    compilation_id: int
    title: str
    description: Optional[str] = None
    tags: Optional[List[str]] = None
    scheduled_at: Optional[datetime] = None
    metadata: Optional[Dict[str, Any]] = None

class TikTokPostCreate(TikTokPostBase):
    pass

class TikTokPostUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    tags: Optional[List[str]] = None
    status: Optional[str] = None
    scheduled_at: Optional[datetime] = None
    metadata: Optional[Dict[str, Any]] = None

class TikTokPost(TikTokPostBase):
    id: int
    video_id: Optional[str] = None
    video_url: Optional[str] = None
    status: str
    published_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
