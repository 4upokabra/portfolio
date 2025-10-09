"""Root API router."""

from fastapi import APIRouter

from .v1 import pipelines, releases, quotas


api_router = APIRouter()
api_router.include_router(pipelines.router, prefix="/pipelines", tags=["pipelines"])
api_router.include_router(releases.router, prefix="/releases", tags=["releases"])
api_router.include_router(quotas.router, prefix="/quotas", tags=["quotas"])

