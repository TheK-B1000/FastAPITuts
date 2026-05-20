"""
Application configuration — loads settings from environment variables.

Uses pydantic-settings so every config value is typed and validated at startup.
If a required env var is missing, the app crashes immediately with a clear error
instead of failing silently at runtime.
"""

from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    # ── App metadata ──────────────────────────────────────────────
    app_name: str = "Mission Control AI"
    app_version: str = "0.1.0"
    debug: bool = False

    # ── Database ──────────────────────────────────────────────────
    database_url: str = "sqlite:///./mission_control.db"

    # ── Auth / JWT (Phase 2 — leave defaults for now) ─────────────
    secret_key: str = "CHANGE-ME-before-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
    }


@lru_cache()
def get_settings() -> Settings:
    """Cached settings singleton — reads .env once, reuses everywhere."""
    return Settings()
