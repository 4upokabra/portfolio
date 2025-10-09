"""Versioned API router."""

from fastapi import APIRouter

from . import flows, agents


api_router = APIRouter()
api_router.include_router(flows.router, prefix="/flows", tags=["flows"])
api_router.include_router(agents.router, prefix="/agents", tags=["agents"])

