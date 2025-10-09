"""Configuration for Ops Insight Platform API."""

from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_prefix="OIP_")

    app_name: str = "Ops Insight Platform"
    environment: Literal["local", "dev", "prod"] = "local"
    api_prefix: str = "/api/v1"

    database_url: str = "postgresql+asyncpg://user:password@localhost:5432/ops_insight"
    redis_url: str = "redis://localhost:6379/7"
    celery_broker_url: str = "redis://localhost:6379/8"

    prometheus_enabled: bool = True
    sentry_dsn: str | None = None


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]

