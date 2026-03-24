from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey, DateTime, JSON, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class VideoAnalytics(Base):
    __tablename__ = "video_analytics"
    
    id = Column(Integer, primary_key=True, index=True)
    post_id = Column(Integer, ForeignKey("tiktok_posts.id"))
    view_count = Column(Integer, default=0)  # 播放量
    like_count = Column(Integer, default=0)  # 点赞量
    comment_count = Column(Integer, default=0)  # 评论量
    share_count = Column(Integer, default=0)  # 转发量
    complete_watch_rate = Column(Float, default=0.0)  # 完播率
    follower_growth = Column(Integer, default=0)  # 粉丝增长数
    engagement_rate = Column(Float, default=0.0)  # 互动率
    metadata = Column(JSON)  # 其他元数据
    collected_at = Column(DateTime, default=datetime.utcnow)  # 数据采集时间
    
    post = relationship("TikTokPost")

class AnalyticsReport(Base):
    __tablename__ = "analytics_reports"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    report_type = Column(String(50))  # daily, weekly, monthly
    report_date = Column(DateTime)  # 报告日期
    title = Column(String(255))
    summary = Column(Text)  # 报告摘要
    data = Column(JSON)  # 报告数据
    metadata = Column(JSON)  # 其他元数据
    created_at = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User")

class ContentRecommendation(Base):
    __tablename__ = "content_recommendations"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    recommendation_type = Column(String(50))  # topic, duration, time
    recommendation = Column(JSON)  # 推荐内容
    confidence = Column(Float, default=0.0)  # 推荐置信度
    metadata = Column(JSON)  # 其他元数据
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user = relationship("User")
