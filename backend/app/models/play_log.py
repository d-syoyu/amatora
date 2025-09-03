from sqlalchemy import Column, String, Integer, Boolean, DateTime, ForeignKey, JSON
from datetime import datetime
import uuid

from ..database import Base

class PlayLog(Base):
    __tablename__ = "play_logs"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id"))
    track_id = Column(String(36), ForeignKey("tracks.id"))
    session_id = Column(String(100))  # セッション識別
    played_duration = Column(Integer)  # 再生時間（秒）
    completed = Column(Boolean, default=False)  # 完全再生
    liked = Column(Boolean, default=False)
    saved = Column(Boolean, default=False)
    skipped = Column(Boolean, default=False)
    recommendation_reason = Column(String(500))  # 推薦理由
    context = Column(JSON)  # 再生コンテキスト（時間、場所等）
    created_at = Column(DateTime, default=datetime.utcnow)