# ─────────────────────────────────────────────────────────────────────────────
# settings.py
#
# Responsibilities:
#   • Load configuration from .env
#   • Validate required environment variables
#   • Centralize application settings
#   • Expose strongly typed configuration values
#   • Prevent hardcoded secrets in source code
# ─────────────────────────────────────────────────────────────────────────────

# ── 1. Import dependencies ───────────────────────────────────────────────────

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


# ── 2. Define application settings class ─────────────────────────────────────
#       Pydantic automatically:
#       • Reads values from .env
#       • Converts types
#       • Validates configuration
#       • Raises useful errors when values are missing

class Settings(BaseSettings):
    """
    Centralized application configuration.

    All configuration values come from:
        .env

    Example:
        GROQ_API_KEY=xxxx
        GROQ_MODEL=llama-3.3-70b-versatile
    """

    # ─────────────────────────────────────────────────────────────────────────
    # GROQ CONFIGURATION
    # ─────────────────────────────────────────────────────────────────────────

    GROQ_API_KEY: str = Field(
        ...,
        description="Groq API key",
    )

    GROQ_MODEL: str = Field(
        default="llama-3.3-70b-versatile",
        description="Groq model name",
    )

    # ─────────────────────────────────────────────────────────────────────────
    # LLM CONFIGURATION
    # ─────────────────────────────────────────────────────────────────────────

    TEMPERATURE: float = Field(
        default=0.3,
        ge=0.0,
        le=2.0,
    )

    MAX_TOKENS: int = Field(
        default=1000,
        gt=0,
    )

    # ─────────────────────────────────────────────────────────────────────────
    # MEMORY CONFIGURATION
    # ─────────────────────────────────────────────────────────────────────────

    MAX_HISTORY_MESSAGES: int = Field(
        default=10,
        gt=0,
    )

    # ─────────────────────────────────────────────────────────────────────────
    # SAFETY CONFIGURATION
    # ─────────────────────────────────────────────────────────────────────────

    ENABLE_SAFEGUARD: bool = Field(
        default=True,
    )

    # ─────────────────────────────────────────────────────────────────────────
    # RATE LIMIT CONFIGURATION
    # ─────────────────────────────────────────────────────────────────────────

    RATE_LIMIT: str = Field(
        default="20/minute",
    )

    # ─────────────────────────────────────────────────────────────────────────
    # PYDANTIC SETTINGS CONFIGURATION
    # ─────────────────────────────────────────────────────────────────────────

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )


# ── 3. Create singleton settings instance ────────────────────────────────────
#       Import this object everywhere in the application.
#
# Example:
#
# from config.settings import settings
# print(settings.GROQ_MODEL)

settings = Settings()