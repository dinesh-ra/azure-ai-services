"""
Centrailezed configuration management for the application. This module provides a single source of truth for all configuration settings, allowing for easy access and modification throughout the codebase. It supports loading configurations from various sources such as environment variables, configuration files, and default values.

Load environment variables from `./env/.env` file if it exists, and make them available as attributes of the `config` object. This allows for easy access to configuration settings without having to import additional libraries or manage multiple configuration files.


Example usage:
    from utils.config import config
    print(config.API_KEY)  # Access an environment variable

"""

import os
from dataclasses import dataclass
from typing import Optional

from dotenv import load_dotenv

load_dotenv(dotenv_path="./env/.env")


def _get(
    name: str, default: Optional[str] = None, required: bool = False
) -> Optional[str]:
    """Helper function to get environment variables with an optional default."""
    value = os.getenv(name, default)
    if required and value is None:
        raise ValueError(f"Required environment variable '{name}' is not set.")
    return value


def _get_int(
    name: str, default: Optional[int] = None, required: bool = False
) -> Optional[int]:
    """Helper function to get environment variables as integers."""
    value = _get(name, default=None, required=required)
    if value is not None:
        try:
            return int(value)
        except ValueError:
            raise ValueError(f"Environment variable '{name}' must be an integer.")

    else:
        if required:
            raise ValueError(f"Required environment variable '{name}' is not set.")
    return default


def _get_float(
    name: str, default: Optional[float] = None, required: bool = False
) -> Optional[float]:
    """Helper function to get environment variables as floats."""
    value = _get(name, default=None, required=required)
    if value is not None:
        try:
            return float(value)
        except ValueError:
            raise ValueError(f"Environment variable '{name}' must be a float.")
    else:
        if required:
            raise ValueError(f"Required environment variable '{name}' is not set.")
    return default


def _get_bool(
    name: str, default: Optional[bool] = None, required: bool = False
) -> Optional[bool]:
    """Helper function to get environment variables as booleans."""
    value = _get(name, default=None, required=required)
    if value is not None:
        if value.lower() in ("true", "1", "yes"):
            return True
        elif value.lower() in ("false", "0", "no"):
            return False
        else:
            raise ValueError(
                f"Environment variable '{name}' must be a boolean (true/false)."
            )
    else:
        if required:
            raise ValueError(f"Required environment variable '{name}' is not set.")
    return default


@dataclass(frozen=True)
class Config:
    """Configuration class that loads settings from environment variables."""

    AZURE_OPENAI_API_KEY: str = _get("AZURE_OPENAI_API_KEY", required=True)
    AZURE_OPENAI_ENDPOINT: str = _get("AZURE_OPENAI_ENDPOINT", required=True)
    AZURE_OPENAI_API_VERSION: str = _get("AZURE_OPENAI_API_VERSION", required=True)
    AZURE_OPENAI_DEPLOYMENT: str = _get("AZURE_OPENAI_DEPLOYMENT", default="gpt-5-nano-2025-08-07")
    LOG_LEVEL: str = _get("LOG_LEVEL", default="INFO")
