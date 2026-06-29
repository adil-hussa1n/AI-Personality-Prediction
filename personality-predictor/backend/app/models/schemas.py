"""
schemas.py
===========
Pydantic models (schemas) for API request/response validation.

WHY PYDANTIC?
  - Automatic input validation with clear error messages
  - Serialization/deserialization to/from JSON
  - Auto-generated OpenAPI documentation
  - Type safety enforced at runtime
"""

from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field, field_validator


# ── Request Models ────────────────────────────────────────

class PredictRequest(BaseModel):
    """Request body for the /predict endpoint."""
    
    text: str = Field(
        ...,
        min_length=50,
        max_length=50_000,
        description="Text to analyze for personality prediction (min 50 chars)",
        examples=["I love exploring new philosophical ideas and spending time alone..."],
    )

    @field_validator("text")
    @classmethod
    def strip_text(cls, v: str) -> str:
        """Strip leading/trailing whitespace from text input."""
        return v.strip()


class BatchPredictRequest(BaseModel):
    """Request body for batch CSV prediction."""
    
    texts: List[str] = Field(
        ...,
        min_length=1,
        max_length=100,
        description="List of texts to predict (max 100)",
    )


# ── Response Models ───────────────────────────────────────

class BookRecommendation(BaseModel):
    """A book recommendation with title and author."""
    title  : str
    author : str


class PersonalityType(BaseModel):
    """Full personality type information enriched with knowledge base data."""
    
    mbti_type         : str               = Field(..., description="MBTI type code (e.g. INTJ)")
    name              : str               = Field(..., description="Personality archetype name")
    tagline           : str               = Field(..., description="Short description tagline")
    description       : str               = Field(..., description="Full personality description")
    strengths         : List[str]         = Field(..., description="Key strengths")
    weaknesses        : List[str]         = Field(..., description="Key weaknesses")
    careers           : List[str]         = Field(..., description="Suitable career paths")
    communication_style : str            = Field(..., description="How this type communicates")
    learning_style    : str               = Field(..., description="How this type learns best")
    leadership_style  : str               = Field(..., description="How this type leads")
    famous_people     : List[str]         = Field(..., description="Famous people with this type")
    suggested_books   : List[BookRecommendation] = Field(..., description="Recommended books")
    growth_suggestions: List[str]         = Field(..., description="Personal growth tips")
    color             : str               = Field(..., description="Brand color for this type")
    emoji             : str               = Field(..., description="Emoji for this type")


class TopPrediction(BaseModel):
    """Single item in the top-N predictions list."""
    rank        : int
    mbti_type   : str
    probability : float
    name        : str
    emoji       : str
    color       : str


class PredictResponse(BaseModel):
    """Full response from the /predict endpoint."""
    
    # Core prediction
    predicted_type    : str   = Field(..., description="Most likely MBTI type")
    confidence        : float = Field(..., ge=0.0, le=1.0, description="Confidence 0–1")
    confidence_pct    : str   = Field(..., description="Confidence as formatted percentage")
    
    # Probability distribution across all 16 types
    all_probabilities : Dict[str, float] = Field(
        ..., description="Probability for each of the 16 MBTI types"
    )
    
    # Top 3 most likely types
    top_3             : List[TopPrediction] = Field(..., description="Top 3 likely types")
    
    # Rich personality data for the predicted type
    personality       : PersonalityType = Field(..., description="Full personality profile")
    
    # Metadata
    text_length       : int    = Field(..., description="Number of characters analyzed")
    word_count        : int    = Field(..., description="Number of words analyzed")
    model_used        : str    = Field(..., description="ML model that made the prediction")
    disclaimer        : str    = Field(
        default=(
            "⚠️ This prediction is for educational and entertainment purposes only. "
            "It is NOT a scientifically validated psychological assessment. "
            "Please consult a qualified mental health professional for clinical assessment."
        )
    )


class BatchPredictItem(BaseModel):
    """Single item in a batch prediction response."""
    index        : int
    predicted_type: str
    confidence   : float
    top_3        : List[TopPrediction]


class BatchPredictResponse(BaseModel):
    """Response for batch CSV prediction."""
    results      : List[BatchPredictItem]
    total_count  : int
    model_used   : str


class ModelInfo(BaseModel):
    """Model metadata and performance metrics."""
    model_name           : str
    model_type           : str
    mbti_classes         : List[str]
    num_classes          : int
    tfidf_vocab_size     : int
    best_model_metrics   : Dict[str, float]
    model_comparison     : Dict[str, Any]
    classification_report: Dict[str, Any]
    confusion_matrix     : List[List[int]]
    class_names          : List[str]
    dataset_stats        : Dict[str, Any]


class HealthResponse(BaseModel):
    """Health check response."""
    status       : str
    environment  : str
    model_loaded : bool
    version      : str


class ErrorResponse(BaseModel):
    """Standard error response body."""
    detail  : str
    code    : str
    field   : Optional[str] = None
