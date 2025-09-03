from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional

from ..database import get_db
from ..routers.auth import get_current_user
from ..models.user import User

router = APIRouter()

@router.post("/tracks")
async def upload_track_mobile(
    file: UploadFile = File(...),
    title: str = Form(...),
    tags: List[str] = Form([]),
    chunk_number: Optional[int] = Form(None),
    total_chunks: Optional[int] = Form(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """モバイルアプリからの楽曲アップロード（チャンクアップロード対応）"""
    
    # Validate file type
    if not file.content_type or not file.content_type.startswith('audio/'):
        raise HTTPException(status_code=400, detail="File must be an audio file")
    
    # TODO: Implement file upload logic
    # - Handle chunk uploads if specified
    # - Save file to storage
    # - Create track record in database
    # - Queue audio processing task
    
    return {
        "message": "Track uploaded successfully",
        "track_id": "temp_track_id",
        "status": "processing"
    }