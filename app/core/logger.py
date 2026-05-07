# app/core/logger.py

from loguru import logger
import os

from app.core.config import get_settings

settings = get_settings()

LOG_PATH = "logs"

if not os.path.exists(LOG_PATH):
    os.makedirs(LOG_PATH)

logger.add(
    f"{LOG_PATH}/application.log",
    rotation="10 MB",
    retention="10 days",
    level=settings.LOG_LEVEL,
    enqueue=True,
    backtrace=True,
    diagnose=True
)


def get_logger():
    """
    Returns configured logger instance.
    """
    return logger