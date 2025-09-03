from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from .database import engine, Base
from .routers import auth, tracks, recommendations, mobile, upload
from .config import settings

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create database tables
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(
    title="Amatora API",
    description="Indie music discovery platform API",
    version="1.0.0",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/auth", tags=["authentication"])
app.include_router(tracks.router, prefix="/tracks", tags=["tracks"])
app.include_router(recommendations.router, prefix="/recommendations", tags=["recommendations"])
app.include_router(mobile.router, prefix="/mobile", tags=["mobile"])
app.include_router(upload.router, prefix="/upload", tags=["upload"])

@app.get("/")
async def root():
    return {"message": "Amatora API is running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}