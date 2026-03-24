from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey, DateTime, JSON, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class AIScript(Base):
    __tablename__ = "ai_scripts"
    
    id = Column(Integer, primary_key=True, index=True)
    video_id = Column(Integer, ForeignKey("videos.id"))
    content = Column(Text, nullable=False)
    style = Column(String(50))  # 剧情解说、吐槽、深度解析等
    status = Column(String(20), default="pending")  # pending, generated, failed
    metadata = Column(JSON)  # 其他元数据
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    video = relationship("Video")

class AIDubbing(Base):
    __tablename__ = "ai_dubbings"
    
    id = Column(Integer, primary_key=True, index=True)
    script_id = Column(Integer, ForeignKey("ai_scripts.id"))
    audio_path = Column(String(500))
    voice_type = Column(String(50))  # 男声、女声、方言、多语种
    speed = Column(Float)  # 语速
    pitch = Column(Float)  # 音调
    status = Column(String(20), default="pending")  # pending, generated, failed
    metadata = Column(JSON)  # 其他元数据
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    script = relationship("AIScript")

class Subtitle(Base):
    __tablename__ = "subtitles"
    
    id = Column(Integer, primary_key=True, index=True)
    dubbing_id = Column(Integer, ForeignKey("ai_dubbings.id"))
    content = Column(Text, nullable=False)
    start_time = Column(Integer)  # 开始时间，单位毫秒
    end_time = Column(Integer)  # 结束时间，单位毫秒
    language = Column(String(50))  # 语言
    metadata = Column(JSON)  # 其他元数据
    created_at = Column(DateTime, default=datetime.utcnow)
    
    dubbing = relationship("AIDubbing")
