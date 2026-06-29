"""
predict.py (Router)
====================
FastAPI router for all prediction endpoints.

ENDPOINTS:
  POST /predict      - Predict personality from text
  POST /predict-file - Predict personality from .txt file upload
  POST /predict-batch - Batch prediction from multiple texts
"""

import io
import logging
from typing import Annotated

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status

from app.core.config import Settings, get_settings
from app.models.schemas import (
    BatchPredictRequest,
    BatchPredictResponse,
    BatchPredictItem,
    PredictRequest,
    PredictResponse,
    TopPrediction,
    PersonalityType,
    BookRecommendation,
)
from app.services.predictor import PredictorService, get_predictor

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/predict", tags=["Prediction"])


def _build_predict_response(result: dict) -> PredictResponse:
    """
    Build a full PredictResponse from the raw predictor output.
    Handles the nested model construction.
    """
    personality_raw = result.get("personality", {})

    # Build book recommendations
    books = [
        BookRecommendation(title=b["title"], author=b["author"])
        for b in personality_raw.get("suggested_books", [])
    ]

    # Build personality object
    personality = PersonalityType(
        mbti_type          = result["predicted_type"],
        name               = personality_raw.get("name", result["predicted_type"]),
        tagline            = personality_raw.get("tagline", ""),
        description        = personality_raw.get("description", ""),
        strengths          = personality_raw.get("strengths", []),
        weaknesses         = personality_raw.get("weaknesses", []),
        careers            = personality_raw.get("careers", []),
        communication_style= personality_raw.get("communication_style", ""),
        learning_style     = personality_raw.get("learning_style", ""),
        leadership_style   = personality_raw.get("leadership_style", ""),
        famous_people      = personality_raw.get("famous_people", []),
        suggested_books    = books,
        growth_suggestions = personality_raw.get("growth_suggestions", []),
        color              = personality_raw.get("color", "#6C63FF"),
        emoji              = personality_raw.get("emoji", "🧠"),
    )

    # Build top-3
    top_3 = [TopPrediction(**t) for t in result["top_3"]]

    return PredictResponse(
        predicted_type    = result["predicted_type"],
        confidence        = result["confidence"],
        confidence_pct    = result["confidence_pct"],
        all_probabilities = result["all_probabilities"],
        top_3             = top_3,
        personality       = personality,
        text_length       = result["text_length"],
        word_count        = result["word_count"],
        model_used        = result["model_used"],
    )


@router.post(
    "/",
    response_model=PredictResponse,
    summary="Predict personality from text",
    description=(
        "Analyzes the provided text using NLP and Machine Learning to predict "
        "the user's MBTI personality type. For educational purposes only."
    ),
    responses={
        400: {"description": "Text too short or invalid"},
        503: {"description": "Model not loaded"},
    },
)
async def predict_from_text(
    request   : PredictRequest,
    predictor : Annotated[PredictorService, Depends(get_predictor)],
    settings  : Annotated[Settings, Depends(get_settings)],
) -> PredictResponse:
    """
    Predict MBTI personality type from text input.
    
    The text is preprocessed through the NLP pipeline (tokenization,
    stopword removal, lemmatization), vectorized using TF-IDF, and
    classified by the trained ML model.
    """
    if not predictor.is_loaded:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Model not loaded. Please run the training pipeline first.",
        )

    if len(request.text) > settings.MAX_TEXT_LENGTH:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Text exceeds maximum length of {settings.MAX_TEXT_LENGTH} characters.",
        )

    try:
        result = predictor.predict(request.text)
        logger.info(
            f"Prediction: {result['predicted_type']} "
            f"(confidence: {result['confidence_pct']}, "
            f"words: {result['word_count']})"
        )
        return _build_predict_response(result)

    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(e))
    except Exception as e:
        logger.exception(f"Unexpected prediction error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Prediction failed due to an internal error.",
        )


@router.post(
    "/file",
    response_model=PredictResponse,
    summary="Predict personality from uploaded .txt file",
    description="Upload a .txt file and receive a personality prediction.",
)
async def predict_from_file(
    file      : Annotated[UploadFile, File(description="Text file (.txt) to analyze")],
    predictor : Annotated[PredictorService, Depends(get_predictor)],
    settings  : Annotated[Settings, Depends(get_settings)],
) -> PredictResponse:
    """
    Predict MBTI type from a uploaded text file.
    
    Accepts .txt files up to MAX_FILE_SIZE_MB in size.
    """
    if not predictor.is_loaded:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Model not loaded.",
        )

    # Validate file type
    if not file.filename or not file.filename.lower().endswith(".txt"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only .txt files are accepted.",
        )

    # Read file content
    content = await file.read()

    # Validate file size
    max_bytes = settings.MAX_FILE_SIZE_MB * 1024 * 1024
    if len(content) > max_bytes:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"File exceeds maximum size of {settings.MAX_FILE_SIZE_MB}MB.",
        )

    # Decode
    try:
        text = content.decode("utf-8")
    except UnicodeDecodeError:
        try:
            text = content.decode("latin-1")
        except Exception:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Could not decode file. Ensure the file is a valid UTF-8 text file.",
            )

    if len(text.strip()) < settings.MIN_TEXT_LENGTH:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File text is too short. Minimum {settings.MIN_TEXT_LENGTH} characters required.",
        )

    try:
        result = predictor.predict(text)
        logger.info(
            f"File prediction: {file.filename} → {result['predicted_type']} "
            f"(confidence: {result['confidence_pct']})"
        )
        return _build_predict_response(result)

    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        logger.exception(f"File prediction error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="File prediction failed.",
        )


@router.post(
    "/batch",
    response_model=BatchPredictResponse,
    summary="Batch predict from multiple texts",
    description="Predict personality types for up to 100 texts in a single request.",
)
async def predict_batch(
    request   : BatchPredictRequest,
    predictor : Annotated[PredictorService, Depends(get_predictor)],
) -> BatchPredictResponse:
    """
    Batch prediction endpoint for processing multiple texts at once.
    Useful for CSV upload workflows.
    """
    if not predictor.is_loaded:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Model not loaded.",
        )

    results = []
    for idx, text in enumerate(request.texts):
        try:
            result = predictor.predict(text)
            results.append(
                BatchPredictItem(
                    index        = idx,
                    predicted_type= result["predicted_type"],
                    confidence   = result["confidence"],
                    top_3        = [TopPrediction(**t) for t in result["top_3"]],
                )
            )
        except Exception as e:
            logger.warning(f"Batch item {idx} failed: {e}")
            results.append(
                BatchPredictItem(
                    index        = idx,
                    predicted_type= "ERROR",
                    confidence   = 0.0,
                    top_3        = [],
                )
            )

    return BatchPredictResponse(
        results    = results,
        total_count= len(results),
        model_used = predictor.get_model_info().get("model_name", "Unknown"),
    )
