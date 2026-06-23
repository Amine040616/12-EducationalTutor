# ─────────────────────────────────────────────────────────────────────────────
# schemas.py
#
# Responsibilities:
#   • Define API request models
#   • Define API response models
#   • Ensure type safety for FastAPI
# ─────────────────────────────────────────────────────────────────────────────

from pydantic import BaseModel, Field


# ── Chat Request ─────────────────────────────────────────────────────────────

class ChatRequest(BaseModel):
    """
    Incoming user message payload.
    """

    session_id: str = Field(
        ...,
        description="Unique session identifier for memory tracking",
    )

    message: str = Field(
        ...,
        min_length=1,
        description="User input message",
    )

    safety_enabled: bool = Field(
        default=True,
        description="Enable or disable safeguards",
    )


# ── Chat Response ────────────────────────────────────────────────────────────

class ChatResponse(BaseModel):
    """
    Response returned to frontend.
    """

    session_id: str
    response: str
    safe: bool = True


# ── Health Response ──────────────────────────────────────────────────────────

class HealthResponse(BaseModel):
    status: str
    message: str