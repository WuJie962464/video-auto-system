from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey, DateTime, JSON, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class Video(Base):
    __tablename__ = "videos"
    
    id = Column(Integer, primary_key=True, index=True)
    resource_id = Column(Integer, ForeignKey("resources.id"))
    title = Column(String(255), nullable=False)
    status = Column(String(20), default="pending")  # pending, processing, completed, failed
    input_path = Column(String(500))
    output_path = Column(String(500))
    duration = Column(Integer)  # 视频时长，单位秒
    resolution = Column(String(50))
    clip_rules = Column(JSON)  # 剪辑规则
    metadata = Column(JSON)  # 其他元数据
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    resource = relationship("Resource")

class ClipSegment(Base):
    __tablename__ = "clip_segments"
    
    id = Column(Integer, primary_key=True, index=True)
    video_id = Column(Integer, ForeignKey("videos.id"))
    start_time = Column(Integer)  # 开始时间，单位秒
    end_time = Column(Integer)  # 结束时间，单位秒
    type = Column(String(50))  # 片段类型：高潮、名场面、台词等
    score = Column(Float)  # 片段评分
    metadata = Column(JSON)  # 片段元数据
    created_at = Column(DateTime, default=datetime.utcnow)
    
    video = relationship("Video")
