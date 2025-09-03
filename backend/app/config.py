from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./amatora_mobile.db"
    REDIS_URL: str = "redis://localhost:6379"
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # CORS settings
    CORS_ORIGINS: List[str] = ["http://localhost:8081", "http://localhost:19006"]
    
    # Firebase settings
    FCM_CREDENTIALS_PATH: str = "/app/fcm-credentials.json"
    
    # File upload settings
    MAX_FILE_SIZE: int = 100 * 1024 * 1024  # 100MB
    UPLOAD_DIR: str = "uploads"
    
    # Audio processing settings
    AUDIO_SAMPLE_RATE: int = 22050
    AUDIO_FEATURE_DIM: int = 512
    
    class Config:
        env_file = ".env"

settings = Settings()