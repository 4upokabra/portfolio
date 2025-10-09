"""Dependency providers."""

from functools import lru_cache

from .research_service import ResearchService


@lru_cache(maxsize=1)
def get_research_service() -> ResearchService:
    return ResearchService()

