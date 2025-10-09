"""Telegram bot stub using aiogram."""

from __future__ import annotations

from aiogram import Bot, Dispatcher

from ..core.config import get_settings
from ..core.logging import get_logger


log = get_logger(__name__)
settings = get_settings()


def create_telegram_dispatcher() -> Dispatcher | None:
    """Return configured dispatcher or None if token missing."""

    if not settings.telegram_bot_token:
        log.warning("Telegram token not configured; bot disabled")
        return None
    bot = Bot(token=settings.telegram_bot_token)
    dp = Dispatcher()
    # Handlers registration would happen here
    return dp

