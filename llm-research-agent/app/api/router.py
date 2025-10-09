"""Root API router."""

from fastapi import APIRouter

from .v1 import researches, providers


api_router = APIRouter()
api_router.include_router(researches.router, prefix="/research", tags=["research"])
api_router.include_router(providers.router, prefix="/providers", tags=["providers"])

