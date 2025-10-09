"""FastAPI entrypoint for Delivery Flow Ops."""

from fastapi import FastAPI

from .core.config import get_settings
from .api.router import api_router
from .monitoring.metrics import metrics_router


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title=settings.app_name)
    app.include_router(api_router, prefix=settings.api_prefix)
    if settings.prometheus_enabled:
        app.include_router(metrics_router)
    return app


app = create_app()

