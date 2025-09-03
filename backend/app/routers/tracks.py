from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def get_tracks():
    """Get all public tracks"""
    return {"tracks": []}

@router.get("/{track_id}")
async def get_track(track_id: str):
    """Get specific track by ID"""
    return {"track": {"id": track_id}}