"""Root API router."""

from fastapi import APIRouter

from .v1 import incidents, dashboards, users


api_router = APIRouter()
api_router.include_router(incidents.router, prefix="/incidents", tags=["incidents"])
api_router.include_router(dashboards.router, prefix="/dashboards", tags=["dashboards"])
api_router.include_router(users.router, prefix="/users", tags=["users"])

