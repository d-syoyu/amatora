from sqlalchemy import Column, String, DateTime, Boolean, JSON
from datetime import datetime
import uuid

from ..database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String(255), unique=True, nullable=False)
    hashed_password = Column(String(255))
    role = Column(String(20), default="listener")  # listener, artist, admin
    preferences = Column(JSON, default={})  # 音楽嗜好データ
    device_tokens = Column(JSON, default=[])  # FCMトークン
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)