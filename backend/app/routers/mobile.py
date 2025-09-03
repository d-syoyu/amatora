from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional, List, Dict, Any

from ..database import get_db
from ..routers.auth import get_current_user
from ..models.user import User

router = APIRouter()

@router.get("/recommendations")
async def get_mobile_recommendations(
    limit: int = 20,
    cursor: Optional[str] = None,
    context: Optional[Dict[str, Any]] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """モバイル最適化された推薦API"""
    # TODO: Implement recommendation logic
    mock_tracks = [
        {
            "id": f"track_{i}",
            "title": f"Sample Track {i}",
            "artist": f"Artist {i}",
            "artistId": f"artist_{i}",
            "url": f"https://example.com/track_{i}.mp3",
            "artwork": f"https://example.com/artwork_{i}.jpg",
            "duration": 180 + i * 10,
            "genre": "indie" if i % 2 == 0 else "electronic",
            "tags": ["experimental", "ambient"],
            "isOriginal": True,
            "isPublic": True,
            "playCount": i * 100,
            "likeCount": i * 10
        }
        for i in range(1, limit + 1)
    ]
    
    return {
        "tracks": mock_tracks,
        "cursor": f"cursor_{limit}",
        "hasMore": True
    }

@router.post("/sync")
async def sync_offline_data(
    play_logs: List[Dict[str, Any]],
    preferences: Dict[str, Any],
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """オフライン時の操作データを同期"""
    # TODO: Process play logs and update user preferences
    return {"synced": len(play_logs), "status": "success"}

@router.get("/offline-package")
async def get_offline_package(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """オフライン用データパッケージ配信"""
    # TODO: Generate offline package based on user preferences
    return {
        "tracks": [],
        "user_data": {
            "preferences": current_user.preferences
        },
        "expires_at": "2024-01-01T00:00:00Z"
    }

@router.post("/push-token")
async def register_push_token(
    token: str,
    platform: str,  # ios, android
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """プッシュ通知トークン登録"""
    if not current_user.device_tokens:
        current_user.device_tokens = []
    
    # Remove existing token if exists
    current_user.device_tokens = [
        t for t in current_user.device_tokens 
        if t.get("token") != token
    ]
    
    # Add new token
    current_user.device_tokens.append({
        "token": token,
        "platform": platform,
        "registered_at": "2024-01-01T00:00:00Z"
    })
    
    db.commit()
    
    return {"status": "success", "message": "Push token registered"}