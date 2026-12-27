
from fastapi import FastAPI
from app.api.router import api_router
from app.core.config import settings


app = FastAPI(
    title=settings.APP_NAME,
    description="Backend API for the HomeSync Smart Home Automation Platform",
    version=settings.APP_VERSION,
)

app.include_router(
    api_router,
    prefix=settings.API_V1_PREFIX
)

@app.get("/")
async def root():
    return {
        "message": "Welcome to HomeSync API",
        "status": "running",
        "version": settings.APP_VERSION,
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "homesync-api",
        "environment": settings.ENVIRONMENT,
    }
