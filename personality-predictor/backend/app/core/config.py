"""
config.py
==========
Centralized configuration using Pydantic Settings.

WHY PYDANTIC SETTINGS?
  - Reads values from environment variables automatically
  - Validates types and provides sensible defaults
  - Single source of truth for all configuration
  - No hardcoded secrets in code
"""

from functools import lru_cache
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # ── App ───────────────────────────────────────────────
    APP_NAME        : str  = "AI Personality Predictor API"
    APP_VERSION     : str  = "1.0.0"
    APP_DESCRIPTION : str  = (
        "REST API for predicting MBTI personality types from text. "
        "For educational purposes only."
    )
    ENVIRONMENT     : str  = "development"
    DEBUG           : bool = False

    # ── Server ────────────────────────────────────────────
    HOST : str = "0.0.0.0"
    PORT : int = 8000

    # ── CORS ──────────────────────────────────────────────
    # Comma-separated list of allowed origins
    CORS_ORIGINS : str = "http://localhost:3000,http://127.0.0.1:3000"

    # ── Model ─────────────────────────────────────────────
    MODEL_PATH : Path = Path(__file__).parent.parent.parent.parent / "model" / "artifacts"

    # ── File Upload ───────────────────────────────────────
    MAX_FILE_SIZE_MB  : int = 5       # Maximum upload size in MB
    MAX_TEXT_LENGTH   : int = 50_000  # Maximum characters for text input
    MIN_TEXT_LENGTH   : int = 50      # Minimum characters for reliable prediction

    @property
    def cors_origins_list(self) -> list[str]:
        """Parse comma-separated CORS origins into a list."""
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",")]

    @property
    def is_production(self) -> bool:
        return self.ENVIRONMENT.lower() == "production"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """
    Cached settings singleton.
    
    Using lru_cache ensures Settings is only instantiated once,
    avoiding repeated disk reads for environment variables.
    """
    return Settings()
