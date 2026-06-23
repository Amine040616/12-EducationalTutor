# ─────────────────────────────────────────────────────────────────────────────
# app.py
#
# Responsibilities:
#   • Load environment variables
#   • Create FastAPI application
#   • Configure CORS
#   • Mount static files
#   • Serve frontend UI
#   • Register API routes
#   • Launch AI Tutor system
# ─────────────────────────────────────────────────────────────────────────────

# ── 1. Imports ───────────────────────────────────────────────────────────────

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse

from dotenv import load_dotenv

from api.routes import router as api_router

from utils.logger import app_logger


# ── 2. Load environment variables ────────────────────────────────────────────

load_dotenv()


# ── 3. Create FastAPI app ────────────────────────────────────────────────────

app = FastAPI(
    title="Ethical AI Educational Tutor",
    description="LLM-based tutor with safety safeguards",
    version="1.0.0"
)


# ── 4. Configure CORS ────────────────────────────────────────────────────────

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for demo purposes
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── 5. Mount API routes ──────────────────────────────────────────────────────

app.include_router(api_router)


# ── 6. Mount static files (frontend) ─────────────────────────────────────────

app.mount("/static", StaticFiles(directory="static"), name="static")


# ── 7. Frontend route ─────────────────────────────────────────────────────────

@app.get("/", response_class=HTMLResponse)
def serve_frontend():
    """
    Serve main chat UI.
    """

    app_logger.info("Frontend loaded")

    with open("templates/index.html", "r", encoding="utf-8") as f:
        return f.read()


# ── 8. Health check ──────────────────────────────────────────────────────────

@app.get("/health")
def health():
    """
    System health endpoint.
    """

    return {
        "status": "ok",
        "message": "Ethical AI Tutor is running"
    }