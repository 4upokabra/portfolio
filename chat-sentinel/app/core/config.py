"""Application configuration."""

from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Environment configuration for Chat Sentinel."""

    model_config = SettingsConfigDict(env_file=".env", env_prefix="CS_")

    app_name: str = "Chat Sentinel"
    environment: Literal["local", "dev", "prod"] = "local"
    api_prefix: str = "/api/v1"

    database_url: str = "postgresql+asyncpg://user:password@localhost:5432/chat_sentinel"
    redis_url: str = "redis://localhost:6379/1"
    celery_broker_url: str = "redis://localhost:6379/2"

    telegram_bot_token: str | None = None
    slack_bot_token: str | None = None
    slack_signing_secret: str | None = None
    google_service_account_file: str | None = None

    prometheus_enabled: bool = True
    sentry_dsn: str | None = None


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return app settings instance."""

    return Settings()  # type: ignore[call-arg]

