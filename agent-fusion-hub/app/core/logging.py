"""Logging configuration utilities."""

import logging
from typing import Any

from .config import get_settings


def configure_logging() -> None:
    """Configure global logging format and level."""

    settings = get_settings()
    logging.basicConfig(  # noqa: PTH100
        level=getattr(logging, settings.log_level),
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )


def get_logger(name: str) -> logging.Logger:
    """Return module logger configured with application defaults."""

    configure_logging()
    return logging.getLogger(name)

