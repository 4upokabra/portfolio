"""Configuration settings."""

from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_prefix="TCC_")

    app_name: str = "Telemetry Command Center"
    environment: Literal["local", "dev", "prod"] = "local"
    api_prefix: str = "/api/v1"

    database_url: str = "postgresql+asyncpg://user:password@localhost:5432/telemetry"
    redis_url: str = "redis://localhost:6379/9"

    prometheus_enabled: bool = True
    sentry_dsn: str | None = None


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]

