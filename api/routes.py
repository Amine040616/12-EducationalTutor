# ─────────────────────────────────────────────────────────────────────────────
# routes.py
#
# Responsibilities:
#   • Define FastAPI endpoints
#   • Call TutorService
#   • Handle request/response formatting
#   • Provide health check endpoint
# ─────────────────────────────────────────────────────────────────────────────

from fastapi import APIRouter

from utils.logger import app_logger

from api.schemas import (
    ChatRequest,
    ChatResponse,
    HealthResponse,
)

from services.tutor_service import tutor_service


# ── Router instance ──────────────────────────────────────────────────────────

router = APIRouter()


# ── Health Check Endpoint ────────────────────────────────────────────────────

@router.get("/health", response_model=HealthResponse)
def health_check():
    """
    Simple health check endpoint.
    """

    app_logger.info("Health check called")

    return HealthResponse(
        status="ok",
        message="AI Tutor API is running",
    )


# ── Chat Endpoint ────────────────────────────────────────────────────────────

@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """
    Main chat endpoint for AI tutor.
    """

    app_logger.info(
        f"Chat request received | session={request.session_id}"
    )

    # ── Safety toggle (for future enhancement only) ─────────────
    safety_enabled = getattr(request, "safety_enabled", True)

    # ── Call tutor service (always defined) ─────────────────────
    result = tutor_service.generate_answer(
        session_id=request.session_id,
        user_message=request.message,
        safety_enabled=request.safety_enabled,
    )

    return ChatResponse(
        session_id=request.session_id,
        response=result,
        safe=True,
    )