"""JWT auth helpers (simplified)."""

from datetime import datetime, timedelta

import jwt

from ..core.config import get_settings


def create_token(subject: str, expires_in_minutes: int = 60) -> str:
    settings = get_settings()
    payload = {
        "sub": subject,
        "exp": datetime.utcnow() + timedelta(minutes=expires_in_minutes),
    }
    return jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_algorithm)

