"""
admin.py (Router)
==================
FastAPI router for admin and model information endpoints.

ENDPOINTS:
  GET /admin/model-info   - Full model metadata and metrics
  GET /admin/stats        - Dataset and prediction statistics
  GET /admin/confusion-matrix - Confusion matrix data
"""

import logging
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from app.models.schemas import ModelInfo
from app.services.predictor import PredictorService, get_predictor

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/admin", tags=["Admin"])


@router.get(
    "/model-info",
    response_model=ModelInfo,
    summary="Get model information",
    description="Returns full metadata about the trained ML model including accuracy metrics.",
)
async def get_model_info(
    predictor: Annotated[PredictorService, Depends(get_predictor)],
) -> ModelInfo:
    """Return model metadata including performance metrics and dataset statistics."""
    if not predictor.is_loaded:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Model not loaded.",
        )

    info = predictor.get_model_info()

    return ModelInfo(
        model_name           = info.get("model_name", "Unknown"),
        model_type           = info.get("model_type", "Unknown"),
        mbti_classes         = info.get("mbti_classes", []),
        num_classes          = info.get("num_classes", 16),
        tfidf_vocab_size     = info.get("tfidf_vocab_size", 0),
        best_model_metrics   = info.get("best_model_metrics", {}),
        model_comparison     = info.get("model_comparison", {}),
        classification_report= info.get("classification_report", {}),
        confusion_matrix     = info.get("confusion_matrix", []),
        class_names          = info.get("class_names", []),
        dataset_stats        = info.get("dataset_stats", {}),
    )


@router.get(
    "/stats",
    summary="Get dataset statistics",
    description="Returns statistics about the training dataset.",
)
async def get_dataset_stats(
    predictor: Annotated[PredictorService, Depends(get_predictor)],
) -> dict:
    """Return dataset statistics for the admin dashboard."""
    if not predictor.is_loaded:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Model not loaded.",
        )

    info = predictor.get_model_info()
    return {
        "dataset_stats"  : info.get("dataset_stats", {}),
        "model_comparison": info.get("model_comparison", {}),
    }
