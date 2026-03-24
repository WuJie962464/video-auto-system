from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey, DateTime, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class TikTokAccount(Base):
    __tablename__ = "tiktok_accounts"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    nickname = Column(String(255))
    username = Column(String(255))
    avatar_url = Column(String(500))
    access_token = Column(String(500))
    refresh_token = Column(String(500))
    expires_at = Column(DateTime)
    status = Column(String(20), default="active")  # active, expired, invalid
    group_name = Column(String(100))
    metadata = Column(JSON)  # 其他元数据，如粉丝数、作品数等
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user = relationship("User")
    posts = relationship("TikTokPost", back_populates="account")

class TikTokPost(Base):
    __tablename__ = "tiktok_posts"
    
    id = Column(Integer, primary_key=True, index=True)
    account_id = Column(Integer, ForeignKey("tiktok_accounts.id"))
    compilation_id = Column(Integer, ForeignKey("compilations.id"))
    video_id = Column(String(100))  # 抖音视频ID
    video_url = Column(String(500))  # 抖音视频链接
    title = Column(String(255))
    description = Column(Text)
    tags = Column(JSON)  # 话题标签
    status = Column(String(20), default="pending")  # pending, processing, completed, failed
    scheduled_at = Column(DateTime)  # 定时发布时间
    published_at = Column(DateTime)  # 实际发布时间
    metadata = Column(JSON)  # 其他元数据，如发布结果等
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    account = relationship("TikTokAccount", back_populates="posts")
    compilation = relationship("Compilation")
