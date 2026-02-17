"""
Centralized logging utility for the application.

Provides get_logger(category, name) that writes logs to logs/{category}/{name}.log with timestamps in IST (Asia/Kolkata timezone). Logs are formatted as [YYYY-MM-DD HH:MM:SS] message.

Example usage:
    from utils.logger import get_logger
    logger = get_logger("my_category", "my_log")
    logger.info("This is an info message.")

Categories can be any logical grouping of logs (e.g., "api", "database", "auth"). 

This function is idemponent and will not attach multiple handlers if called multiple times with the same category and name. It ensures that logs are written to the correct file and that the directory structure is created if it does not exist.

"""

import logging
import logging.handlers
import os
from datetime import datetime
from typing import Optional

# Required for timezone handling in Python 3.9+. If using an older version, consider using pytz or dateutil instead.
from zoneinfo import ZoneInfo

IST_TZ_NAME = "Asia/Kolkata"

class ISTFormatter(logging.Formatter):
    """Logging formatter that formats timestamps in IST timezone."""

    def formatTime(self, record: logging.LogRecord, datefmt: Optional[str] = None) -> str:
        dt = datetime.fromtimestamp(record.created, tz=ZoneInfo(IST_TZ_NAME))
        if datefmt:
            return dt.strftime(datefmt)
        else:
            return dt.strftime("%Y-%m-%d %H:%M:%S")


def _sanitize(name: str) -> str:
    """Sanitize the name to be filesystem-friendly."""
    return "".join(c for c in name if c.isalnum() or c in (' ', '_', '-')).rstrip()

def get_logger(category: str, name: str, level: int = logging.INFO) -> logging.Logger:
    """
    Return a configured logger.
    
    Parameters:
    - category: Logical grouping for the logs (e.g., "api", "database").
    - name: Name of the log file (without extension).
    - level: Logging level (default: logging.INFO).

    """
    
    category = _sanitize(category)
    name = _sanitize(name)

    logger = logging.getLogger(f"{category}.{name}")
    logger.setLevel(level)

    # If logger already has handlers, return it without adding new ones
    if logger.handlers:
        return logger
    
    logger.propagate = False  # Prevent log messages from being propagated to the root logger

    # Create logs directory if it doesn't exist
    log_dir = os.path.join("logs", category)
    os.makedirs(log_dir, exist_ok=True)

    # Create file handler with IST timezone formatting
    log_file = os.path.join(log_dir, f"{name}.log")
    handler = logging.handlers.RotatingFileHandler(
        log_file,
        maxBytes=1024 * 1024 * 15,  # 15MB
        backupCount=5
    )
    
    formatter = ISTFormatter("[%(asctime)s] %(levelname)s - %(message)s")
    handler.setFormatter(formatter)

    logger.addHandler(handler)
    
    return logger