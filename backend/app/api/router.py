from fastapi import APIRouter

from app.api import devices

api_router = APIRouter()


# API status endpoint
@api_router.get("/status")
async def api_status():
    return {
        "message": "HomeSync API v1 is working",
        "status": "operational"
    }


# Device management endpoints
api_router.include_router(
    devices.router,
    prefix="/devices",
    tags=["Devices"]
)