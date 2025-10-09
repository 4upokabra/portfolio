"""Dependency providers."""

from functools import lru_cache

from .incident_service import IncidentService
from .dashboard_service import DashboardService
from .user_service import UserService


@lru_cache(maxsize=1)
def get_incident_service() -> IncidentService:
    return IncidentService()


@lru_cache(maxsize=1)
def get_dashboard_service() -> DashboardService:
    return DashboardService()


@lru_cache(maxsize=1)
def get_user_service() -> UserService:
    return UserService()

