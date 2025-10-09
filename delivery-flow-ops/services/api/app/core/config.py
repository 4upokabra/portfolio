"""Application configuration for Delivery Flow Ops API."""

from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_prefix="DFO_")

    app_name: str = "Delivery Flow Ops API"
    environment: Literal["local", "dev", "prod"] = "local"
    api_prefix: str = "/api/v1"

    database_url: str = "postgresql+asyncpg://user:password@localhost:5432/delivery_flow_ops"
    redis_url: str = "redis://localhost:6379/3"
    celery_broker_url: str = "redis://localhost:6379/4"

    jwt_secret: str = "changeme"
    jwt_algorithm: str = "HS256"
    jwt_expires_minutes: int = 60

    prometheus_enabled: bool = True
    sentry_dsn: str | None = None


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]

