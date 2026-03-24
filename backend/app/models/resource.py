from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey, DateTime, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class Resource(Base):
    __tablename__ = "resources"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    url = Column(String(500), nullable=False)
    type = Column(String(50))  # movie, tv, variety, anime
    source = Column(String(100))  # 资源来源站点
    status = Column(String(20), default="pending")  # pending, downloading, downloaded, processed, failed
    file_path = Column(String(500))
    file_size = Column(Integer)  # 文件大小，单位字节
    resolution = Column(String(50))
    duration = Column(Integer)  # 视频时长，单位秒
    md5_hash = Column(String(32))  # 用于去重
    metadata = Column(JSON)  # 其他元数据
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class ResourceSite(Base):
    __tablename__ = "resource_sites"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    url = Column(String(500), nullable=False)
    type = Column(String(50))  # bt, magnet, http, netdisk
    crawl_rules = Column(JSON)  # 爬取规则
    is_active = Column(Boolean, default=True)
    last_check_time = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
