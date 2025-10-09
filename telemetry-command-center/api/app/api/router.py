"""Root API router."""

from fastapi import APIRouter

from .v1 import incidents, metrics


api_router = APIRouter()
api_router.include_router(incidents.router, prefix="/incidents", tags=["incidents"])
api_router.include_router(metrics.router, prefix="/metrics", tags=["metrics"])

