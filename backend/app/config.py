"""Application configuration loaded from environment variables."""

from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR / ".env"


class Settings(BaseSettings):
    """Typed application settings for SurfaceAI Backend."""

    app_name: str = Field(
        default="SurfaceAI Backend",
        description="Display name of the FastAPI application.",
    )
    app_version: str = Field(
        default="1.0.0",
        description="Semantic version of the backend API.",
    )
    app_env: str = Field(
        default="development",
        description="Runtime environment (development, staging, production).",
    )
    debug: bool = Field(
        default=False,
        description="Enable debug mode. Keep False outside local debugging.",
    )
    host: str = Field(
        default="127.0.0.1",
        description="Server bind host for local execution.",
    )
    port: int = Field(
        default=8000,
        ge=1,
        le=65535,
        description="Server bind port for local execution.",
    )

    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings instance to avoid re-reading .env per request."""
    return Settings()
