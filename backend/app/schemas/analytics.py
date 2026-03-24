from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, Any, List

class VideoAnalyticsBase(BaseModel):
    post_id: int
    view_count: Optional[int] = 0
    like_count: Optional[int] = 0
    comment_count: Optional[int] = 0
    share_count: Optional[int] = 0
    complete_watch_rate: Optional[float] = 0.0
    follower_growth: Optional[int] = 0
    engagement_rate: Optional[float] = 0.0
    metadata: Optional[Dict[str, Any]] = None

class VideoAnalyticsCreate(VideoAnalyticsBase):
    pass

class VideoAnalyticsUpdate(BaseModel):
    view_count: Optional[int] = None
    like_count: Optional[int] = None
    comment_count: Optional[int] = None
    share_count: Optional[int] = None
    complete_watch_rate: Optional[float] = None
    follower_growth: Optional[int] = None
    engagement_rate: Optional[float] = None
    metadata: Optional[Dict[str, Any]] = None

class VideoAnalytics(VideoAnalyticsBase):
    id: int
    collected_at: datetime
    
    class Config:
        from_attributes = True

class AnalyticsReportBase(BaseModel):
    report_type: str
    report_date: datetime
    title: str
    summary: Optional[str] = None
    data: Optional[Dict[str, Any]] = None
    metadata: Optional[Dict[str, Any]] = None

class AnalyticsReportCreate(AnalyticsReportBase):
    pass

class AnalyticsReportUpdate(BaseModel):
    title: Optional[str] = None
    summary: Optional[str] = None
    data: Optional[Dict[str, Any]] = None
    metadata: Optional[Dict[str, Any]] = None

class AnalyticsReport(AnalyticsReportBase):
    id: int
    user_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class ContentRecommendationBase(BaseModel):
    recommendation_type: str
    recommendation: Dict[str, Any]
    confidence: Optional[float] = 0.0
    metadata: Optional[Dict[str, Any]] = None

class ContentRecommendationCreate(ContentRecommendationBase):
    pass

class ContentRecommendationUpdate(BaseModel):
    recommendation: Optional[Dict[str, Any]] = None
    confidence: Optional[float] = None
    metadata: Optional[Dict[str, Any]] = None

class ContentRecommendation(ContentRecommendationBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
