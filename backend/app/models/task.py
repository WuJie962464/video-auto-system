from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey, DateTime, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class Task(Base):
    __tablename__ = "tasks"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    group_name = Column(String(50))
    status = Column(String(20), default="pending")  # pending, running, completed, failed
    execution_cycle = Column(String(20))  # once, daily, weekly, monthly
    crawl_rules = Column(JSON, nullable=False)
    clip_rules = Column(JSON, nullable=False)
    dubbing_rules = Column(JSON, nullable=False)
    publish_rules = Column(JSON, nullable=False)
    created_by = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    creator = relationship("User")
