"""Application configuration."""

from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_prefix="LRA_")

    app_name: str = "LLM Research Agent"
    environment: Literal["local", "dev", "prod"] = "local"
    api_prefix: str = "/api/v1"

    redis_url: str = "redis://localhost:6379/5"
    postgres_url: str = "postgresql+asyncpg://user:password@localhost:5432/llm_research"
    celery_broker_url: str = "redis://localhost:6379/6"

    openai_api_key: str | None = None
    deepseek_api_key: str | None = None
    gemini_api_key: str | None = None
    perplexity_api_key: str | None = None
    google_search_api_key: str | None = None

    prometheus_enabled: bool = True
    sentry_dsn: str | None = None


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]

