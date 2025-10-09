"""Slack bot stub using Bolt."""

from __future__ import annotations

from slack_bolt import App

from ..core.config import get_settings
from ..core.logging import get_logger


log = get_logger(__name__)
settings = get_settings()


def create_slack_app() -> App | None:
    if not settings.slack_bot_token or not settings.slack_signing_secret:
        log.warning("Slack credentials missing; bot disabled")
        return None
    app = App(token=settings.slack_bot_token, signing_secret=settings.slack_signing_secret)
    return app

