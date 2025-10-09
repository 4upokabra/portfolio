"""Logging configuration utilities."""

import logging

from .config import get_settings


def configure_logging() -> None:
    """Configure logging using settings."""

    settings = get_settings()
    logging.basicConfig(  # noqa: PTH100
        level=getattr(logging, "INFO" if settings.environment == "prod" else "DEBUG"),
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )


def get_logger(name: str) -> logging.Logger:
    """Return logger instance."""

    configure_logging()
    return logging.getLogger(name)

