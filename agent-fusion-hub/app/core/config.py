"""Application configuration settings."""

from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Environment-driven configuration for the Agent Fusion Hub."""

    model_config = SettingsConfigDict(env_file=".env", env_prefix="AFH_")

    app_name: str = "Agent Fusion Hub"
    environment: Literal["local", "dev", "prod"] = "local"
    api_prefix: str = "/api/v1"
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"

    redis_url: str = "redis://localhost:6379/0"
    kafka_bootstrap_servers: str = "localhost:9092"
    vector_store_url: str = "postgresql+psycopg://user:password@localhost:5432/afh_vector"

    openai_api_key: str | None = None
    deepseek_api_key: str | None = None
    gemini_api_key: str | None = None

    request_timeout_seconds: int = 45
    max_concurrent_flows: int = 8

    prometheus_enabled: bool = True
    sentry_dsn: str | None = None


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return cached settings instance."""

    return Settings()  # type: ignore[call-arg]

