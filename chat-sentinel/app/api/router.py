"""Root API router."""

from fastapi import APIRouter

from .v1 import incidents, channels


api_router = APIRouter()
api_router.include_router(incidents.router, prefix="/incidents", tags=["incidents"])
api_router.include_router(channels.router, prefix="/channels", tags=["channels"])

