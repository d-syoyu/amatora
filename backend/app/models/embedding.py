from sqlalchemy import Column, DateTime, ForeignKey, String
from datetime import datetime

from ..database import Base

class Embedding(Base):
    __tablename__ = "embeddings"
    
    track_id = Column(String(36), ForeignKey("tracks.id"), primary_key=True)
    vector = Column(String(10000))  # Store as JSON string for SQLite compatibility
    processed_at = Column(DateTime, default=datetime.utcnow)