"""
predictor.py
=============
Core Prediction Service — loads ML model and makes personality predictions.

This service is the bridge between the FastAPI routes and the ML model.

DESIGN PATTERN: Singleton Service
  The PredictorService is initialized once at app startup and reused for
  every request. This avoids loading the heavy ML model on every request
  (which would add ~2-5 seconds of latency per call).

HOW PREDICTION WORKS:
  1. Raw text → MBTIPreprocessor → cleaned text
  2. Cleaned text → TF-IDF vectorizer → sparse feature vector
  3. Feature vector → trained classifier → class probabilities
  4. Top class → MBTI type label
  5. MBTI type → personality knowledge base → rich response
"""

import json
import logging
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import joblib
import numpy as np

logger = logging.getLogger(__name__)

# Add model directory to path so we can import personality_data
MODEL_DIR = Path(__file__).parent.parent.parent.parent / "model"
sys.path.insert(0, str(MODEL_DIR.parent))


class PredictorService:
    """
    Singleton service that wraps the trained ML model.
    
    Attributes:
        model: Trained sklearn classifier
        vectorizer: Fitted TF-IDF vectorizer
        label_encoder: sklearn LabelEncoder for class labels
        model_info: Dictionary of metadata and metrics
        preprocessor: Optional NLP preprocessor
    """

    def __init__(self, model_path: Path) -> None:
        self.model_path     = model_path
        self.model          = None
        self.vectorizer     = None
        self.label_encoder  = None
        self.model_info     : Dict = {}
        self.preprocessor   = None
        self._model_loaded  = False

    def load(self) -> bool:
        """
        Load all model artifacts from disk.
        
        Returns:
            True if successful, False if model files not found.
        """
        try:
            model_file    = self.model_path / "model.joblib"
            vec_file      = self.model_path / "vectorizer.joblib"
            le_file       = self.model_path / "label_encoder.joblib"
            info_file     = self.model_path / "model_info.json"

            if not model_file.exists():
                logger.warning(
                    f"Model file not found at {model_file}. "
                    "Run 'python model/train.py' to train the model first."
                )
                return False

            logger.info("Loading ML model artifacts...")
            self.model         = joblib.load(model_file)
            self.vectorizer    = joblib.load(vec_file)
            self.label_encoder = joblib.load(le_file)

            with open(info_file) as f:
                self.model_info = json.load(f)

            # Try to load NLP preprocessor
            try:
                from model.preprocess import MBTIPreprocessor
                self.preprocessor = MBTIPreprocessor()
                logger.info("NLP preprocessor loaded successfully")
            except Exception as e:
                logger.warning(f"NLP preprocessor unavailable: {e}. Using simple cleaning.")

            self._model_loaded = True
            logger.info(
                f"✅ Model loaded: {self.model_info.get('model_name', 'Unknown')} "
                f"| Accuracy: {self.model_info.get('best_model_metrics', {}).get('accuracy', 'N/A')}"
            )
            return True

        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            return False

    @property
    def is_loaded(self) -> bool:
        return self._model_loaded

    def _clean_text(self, text: str) -> str:
        """
        Preprocess text using the NLP pipeline.
        Falls back to simple cleaning if spaCy isn't available.
        """
        if self.preprocessor:
            return self.preprocessor.clean_text(text)

        # Fallback: simple regex cleaning
        import re
        text = re.sub(r"http\S+", " ", text)
        text = re.sub(
            r"\b(intj|intp|entj|entp|infj|infp|enfj|enfp|"
            r"istj|isfj|estj|esfj|istp|isfp|estp|esfp)\b",
            " ", text.lower(), flags=re.IGNORECASE
        )
        text = re.sub(r"[^a-z\s]", " ", text.lower())
        text = re.sub(r"\s+", " ", text).strip()
        return text

    def predict(self, text: str) -> Dict:
        """
        Make a personality prediction from raw text.
        
        Args:
            text: Raw input text from user
            
        Returns:
            Dictionary with prediction results
            
        Raises:
            RuntimeError: If model is not loaded
            ValueError: If text is too short
        """
        if not self._model_loaded:
            raise RuntimeError("Model not loaded. Run 'python model/train.py' first.")

        if len(text.strip()) < 50:
            raise ValueError("Text is too short for reliable prediction (minimum 50 characters).")

        # Step 1: Preprocess
        cleaned = self._clean_text(text)

        # Step 2: TF-IDF vectorization
        X = self.vectorizer.transform([cleaned])

        # Step 3: Get class probabilities
        # LinearSVC doesn't support predict_proba natively, so we handle it
        try:
            proba_raw = self.model.predict_proba(X)[0]
        except AttributeError:
            # Fallback for LinearSVC: use decision function scores, then softmax
            decision_scores = self.model.decision_function(X)[0]
            proba_raw = self._softmax(decision_scores)

        # Step 4: Map to MBTI class labels
        classes: List[str] = self.label_encoder.classes_.tolist()
        all_probs: Dict[str, float] = {
            cls: round(float(prob), 4)
            for cls, prob in zip(classes, proba_raw)
        }

        # Step 5: Get top prediction
        top_idx       = int(np.argmax(proba_raw))
        predicted_type = classes[top_idx]
        confidence     = float(proba_raw[top_idx])

        # Step 6: Get top-3 predictions
        top_3_indices = np.argsort(proba_raw)[::-1][:3]
        top_3 = []
        
        try:
            from model.personality_data import PERSONALITY_DATA
        except ImportError:
            PERSONALITY_DATA = {}

        for rank, idx in enumerate(top_3_indices, start=1):
            mbti = classes[idx]
            pd_entry = PERSONALITY_DATA.get(mbti, {})
            top_3.append({
                "rank"       : rank,
                "mbti_type"  : mbti,
                "probability": round(float(proba_raw[idx]), 4),
                "name"       : pd_entry.get("name", mbti),
                "emoji"      : pd_entry.get("emoji", "🧠"),
                "color"      : pd_entry.get("color", "#6C63FF"),
            })

        # Step 7: Enrich with personality knowledge base
        personality_info = PERSONALITY_DATA.get(predicted_type, {})

        # Step 8: Build response
        return {
            "predicted_type"   : predicted_type,
            "confidence"       : round(confidence, 4),
            "confidence_pct"   : f"{confidence * 100:.1f}%",
            "all_probabilities": all_probs,
            "top_3"            : top_3,
            "personality"      : personality_info,
            "text_length"      : len(text),
            "word_count"       : len(text.split()),
            "model_used"       : self.model_info.get("model_name", "Unknown"),
        }

    def get_model_info(self) -> Dict:
        """Return model metadata and performance metrics."""
        return self.model_info

    @staticmethod
    def _softmax(x: np.ndarray) -> np.ndarray:
        """
        Numerically stable softmax for converting decision scores to probabilities.
        
        Used as fallback when model doesn't support predict_proba (e.g., LinearSVC).
        
        Softmax: σ(x_i) = e^x_i / Σ e^x_j
        """
        e_x = np.exp(x - np.max(x))  # subtract max for numerical stability
        return e_x / e_x.sum()


# ── Global singleton ──────────────────────────────────────
_predictor_instance: Optional[PredictorService] = None


def get_predictor() -> PredictorService:
    """
    FastAPI dependency injection function.
    Returns the global predictor singleton.
    """
    global _predictor_instance
    if _predictor_instance is None:
        raise RuntimeError("Predictor not initialized. Server startup failed.")
    return _predictor_instance


def initialize_predictor(model_path: Path) -> PredictorService:
    """
    Initialize the global predictor singleton.
    Called once during FastAPI startup.
    """
    global _predictor_instance
    _predictor_instance = PredictorService(model_path)
    _predictor_instance.load()
    return _predictor_instance
