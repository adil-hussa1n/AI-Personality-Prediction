"""
main.py
========
FastAPI Application Entry Point.

This file:
1. Creates the FastAPI app instance
2. Configures CORS middleware
3. Loads the ML model on startup
4. Registers all routers
5. Provides health check endpoint

STARTUP SEQUENCE:
  1. FastAPI app is created
  2. On startup event: ML model artifacts are loaded into memory
  3. Requests come in and are handled by routers
  4. On shutdown: cleanup resources

IMPORTANT: The ML model is loaded ONCE at startup and reused for all
requests. This is the correct pattern for serving ML models in production —
loading the model per-request would add 2-5 seconds per prediction.
"""

import logging
import sys
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

# Configure logging before importing anything else
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    stream=sys.stdout,
)
logger = logging.getLogger(__name__)

from app.core.config import get_settings
from app.routers import predict, admin
from app.services.predictor import initialize_predictor, get_predictor
from app.models.schemas import HealthResponse


# ── Application Lifecycle ─────────────────────────────────

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Manages startup and shutdown logic.
    
    On startup:
      - Load ML model artifacts into memory
      - Initialize NLP preprocessor
    
    On shutdown:
      - Log goodbye (cleanup handled by Python GC)
    """
    settings = get_settings()

    logger.info("=" * 55)
    logger.info("  AI Personality Predictor API — Starting")
    logger.info("=" * 55)
    logger.info(f"  Environment : {settings.ENVIRONMENT}")
    logger.info(f"  Model path  : {settings.MODEL_PATH}")
    logger.info(f"  CORS origins: {settings.cors_origins_list}")

    # Load ML model
    predictor = initialize_predictor(settings.MODEL_PATH)

    if predictor.is_loaded:
        info = predictor.get_model_info()
        logger.info(f"  Model       : {info.get('model_name', 'Unknown')}")
        logger.info(f"  Accuracy    : {info.get('best_model_metrics', {}).get('accuracy', 'N/A')}")
    else:
        logger.warning("  ⚠️  Model not loaded — predictions will return 503")
        logger.warning("  Run 'python model/train.py' to train the model")

    logger.info("=" * 55)
    logger.info("  API ready at http://localhost:8000")
    logger.info("  Docs at     http://localhost:8000/docs")
    logger.info("=" * 55)

    yield  # App runs here

    logger.info("Shutting down AI Personality Predictor API...")


# ── FastAPI App ───────────────────────────────────────────

settings = get_settings()

app = FastAPI(
    title       = settings.APP_NAME,
    description = settings.APP_DESCRIPTION,
    version     = settings.APP_VERSION,
    docs_url    = "/docs",       # Swagger UI
    redoc_url   = "/redoc",      # ReDoc UI
    lifespan    = lifespan,
)


# ── CORS Middleware ───────────────────────────────────────
# CORS (Cross-Origin Resource Sharing) allows the Next.js frontend
# (running on localhost:3000) to call this API (running on localhost:8000).
# Without CORS configuration, browsers block these cross-origin requests.

app.add_middleware(
    CORSMiddleware,
    allow_origins    = settings.cors_origins_list,
    allow_credentials= True,
    allow_methods    = ["GET", "POST", "OPTIONS"],
    allow_headers    = ["*"],
)


# ── Routers ───────────────────────────────────────────────
# Prefix /api/v1 provides versioning — when we release v2 of the API,
# v1 clients continue to work without changes.

app.include_router(predict.router, prefix="/api/v1")
app.include_router(admin.router,   prefix="/api/v1")


# ── Health Check ──────────────────────────────────────────

@app.get(
    "/health",
    response_model=HealthResponse,
    tags=["Health"],
    summary="Health check",
    description="Returns the current health status of the API.",
)
async def health_check() -> HealthResponse:
    """
    Health check endpoint used by:
    - Docker HEALTHCHECK
    - Render/cloud platform monitoring
    - Load balancers
    """
    try:
        predictor = get_predictor()
        model_loaded = predictor.is_loaded
    except RuntimeError:
        model_loaded = False

    return HealthResponse(
        status      = "healthy" if model_loaded else "degraded",
        environment = settings.ENVIRONMENT,
        model_loaded= model_loaded,
        version     = settings.APP_VERSION,
    )


@app.get("/", tags=["Root"])
async def root() -> dict:
    """API root — returns basic info and documentation links."""
    return {
        "name"       : settings.APP_NAME,
        "version"    : settings.APP_VERSION,
        "docs"       : "/docs",
        "health"     : "/health",
        "predict"    : "/api/v1/predict/",
        "model_info" : "/api/v1/admin/model-info",
        "disclaimer" : (
            "This API is for educational purposes only and does NOT provide "
            "scientifically validated psychological assessments."
        ),
    }
