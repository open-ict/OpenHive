from fastapi import APIRouter
from app.api.routes import auth, hives, devices, ingest, readings, health

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(auth.router)
api_router.include_router(hives.router)
api_router.include_router(devices.router)
api_router.include_router(ingest.router)
api_router.include_router(readings.router)
api_router.include_router(health.router)
