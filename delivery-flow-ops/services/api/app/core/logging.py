"""Logging configuration for Delivery Flow Ops API."""

import logging

from .config import get_settings


def configure_logging() -> None:
    settings = get_settings()
    logging.basicConfig(  # noqa: PTH100
        level=getattr(logging, "INFO" if settings.environment == "prod" else "DEBUG"),
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )


def get_logger(name: str) -> logging.Logger:
    configure_logging()
    return logging.getLogger(name)

