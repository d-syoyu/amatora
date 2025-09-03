from sqlalchemy import Column, String, Integer, Boolean, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid

from ..database import Base

class Artist(Base):
    __tablename__ = "artists"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id"))
    name = Column(String(255), nullable=False)
    bio = Column(String(1000))
    avatar_url = Column(String(500))
    social_links = Column(JSON, default={})
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    tracks = relationship("Track", back_populates="artist")

class Track(Base):
    __tablename__ = "tracks"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    artist_id = Column(String(36), ForeignKey("artists.id"))
    title = Column(String(255), nullable=False)
    bpm = Column(Integer)
    key = Column(String(10))
    tags = Column(String(1000))  # Store as JSON string for SQLite
    genre = Column(String(100))
    duration = Column(Integer)  # 秒
    file_size = Column(Integer)  # バイト
    audio_url = Column(String(500))
    artwork_url = Column(String(500))
    waveform_data = Column(JSON)  # 波形データ（可視化用）
    is_original = Column(Boolean, default=True)
    is_public = Column(Boolean, default=False)
    play_count = Column(Integer, default=0)
    like_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    artist = relationship("Artist", back_populates="tracks")