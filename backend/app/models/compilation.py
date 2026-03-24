from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey, DateTime, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class Compilation(Base):
    __tablename__ = "compilations"
    
    id = Column(Integer, primary_key=True, index=True)
    video_id = Column(Integer, ForeignKey("videos.id"))
    dubbing_id = Column(Integer, ForeignKey("ai_dubbings.id"))
    title = Column(String(255), nullable=False)
    status = Column(String(20), default="pending")  # pending, processing, completed, failed
    input_video_path = Column(String(500))
    input_audio_path = Column(String(500))
    output_path = Column(String(500))
    duration = Column(Integer)  # 视频时长，单位秒
    resolution = Column(String(50))
    metadata = Column(JSON)  # 其他元数据
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    video = relationship("Video")
    dubbing = relationship("AIDubbing")

class ComplianceCheck(Base):
    __tablename__ = "compliance_checks"
    
    id = Column(Integer, primary_key=True, index=True)
    compilation_id = Column(Integer, ForeignKey("compilations.id"))
    check_type = Column(String(50))  # copyright, content, platform
    status = Column(String(20), default="pending")  # pending, passed, failed
    result = Column(JSON)  # 检查结果
    metadata = Column(JSON)  # 其他元数据
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    compilation = relationship("Compilation")
