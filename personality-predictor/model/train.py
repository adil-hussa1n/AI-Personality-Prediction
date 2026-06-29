"""
train.py
=========
Full ML Training Pipeline for MBTI Personality Prediction.

PIPELINE OVERVIEW:
------------------
1. Load dataset (CSV)
2. Clean & deduplicate
3. Preprocess text (via MBTIPreprocessor)
4. TF-IDF vectorization
5. Train/test split (stratified by personality type)
6. Train 5 models: LR, SVM, RF, NB, XGBoost
7. Compare model performance (F1-macro)
8. Save best model + vectorizer + label encoder
9. Generate evaluation artifacts (classification report, confusion matrix)

MACHINE LEARNING CONCEPTS:
---------------------------
- STRATIFIED SPLIT: Ensures each class is proportionally represented
  in train/test sets. Critical for imbalanced multi-class data.
  
- F1-MACRO SCORE: Unweighted mean of per-class F1 scores. Better than
  accuracy for multi-class problems with potential class imbalance.
  F1 = 2 × (Precision × Recall) / (Precision + Recall)
  
- CROSS-VALIDATION: Evaluates model on multiple train/test splits to
  get a more reliable performance estimate (reduces variance).
  
- LOGISTIC REGRESSION: Linear model for multi-class classification.
  Uses softmax for probability calibration. Fast and interpretable.
  
- LINEAR SVM: Finds hyperplane maximizing margin between classes.
  Excellent for high-dimensional text data (TF-IDF vectors).
  
- RANDOM FOREST: Ensemble of decision trees. Robust to overfitting.
  Provides feature importance natively.
  
- NAIVE BAYES: Probabilistic model based on Bayes' theorem. Assumes
  feature independence. Very fast, works well for text.
  
- XGBOOST: Gradient boosted trees. State-of-the-art for tabular data.
  Often achieves best accuracy but slowest to train.

USAGE:
    python model/train.py
"""

import os
import json
import logging
import warnings
import time
from pathlib import Path
from typing import Dict, Tuple, Any

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
)
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.preprocessing import LabelEncoder
from sklearn.svm import LinearSVC

# Suppress warnings for cleaner output
warnings.filterwarnings("ignore")

# ── Configure logging ─────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger(__name__)

# ── Paths ─────────────────────────────────────────────────
BASE_DIR       = Path(__file__).parent
DATA_PATH      = BASE_DIR.parent / "data" / "raw" / "mbti_500.csv"
ARTIFACTS_DIR  = BASE_DIR / "artifacts"

# ── Hyperparameters ───────────────────────────────────────
TEST_SIZE      = 0.20   # 80% train, 20% test
RANDOM_STATE   = 42
CV_FOLDS       = 5      # Number of cross-validation folds
TFIDF_MAX_FEAT = 10_000 # Maximum TF-IDF vocabulary size
TFIDF_NGRAM    = (1, 2) # Use unigrams AND bigrams


# ── Preprocess ────────────────────────────────────────────
def load_and_clean_data(path: Path) -> pd.DataFrame:
    """
    Load CSV, remove duplicates and nulls.
    
    Returns:
        Cleaned DataFrame with 'type' and 'posts' columns
    """
    logger.info(f"Loading dataset from {path}")
    df = pd.read_csv(path)
    
    logger.info(f"  Raw shape        : {df.shape}")
    
    # Drop duplicates
    before = len(df)
    df = df.drop_duplicates(subset=["posts"])
    logger.info(f"  Duplicates removed: {before - len(df)}")
    
    # Drop nulls
    df = df.dropna(subset=["type", "posts"])
    logger.info(f"  After cleaning   : {df.shape}")
    
    # Normalize type labels
    df["type"] = df["type"].str.strip().str.upper()
    
    logger.info(f"  Type distribution:\n{df['type'].value_counts().to_string()}")
    return df


def preprocess_texts(df: pd.DataFrame) -> pd.DataFrame:
    """
    Apply NLP preprocessing to all posts.
    Falls back to simple regex cleaning if spaCy isn't available.
    """
    logger.info("Preprocessing text...")
    
    try:
        from model.preprocess import MBTIPreprocessor
        preprocessor = MBTIPreprocessor()
        df["cleaned_posts"] = df["posts"].apply(preprocessor.process_posts)
        logger.info("  Used spaCy + NLTK preprocessor")
    except Exception as e:
        logger.warning(f"  Full preprocessor failed ({e}), using simple cleaning")
        import re
        def simple_clean(text: str) -> str:
            text = re.sub(r"http\S+", " ", str(text))
            text = re.sub(r"\b(intj|intp|entj|entp|infj|infp|enfj|enfp|"
                          r"istj|isfj|estj|esfj|istp|isfp|estp|esfp)\b", 
                          " ", text, flags=re.IGNORECASE)
            text = text.lower()
            text = re.sub(r"[^a-z\s]", " ", text)
            text = re.sub(r"\s+", " ", text).strip()
            return text
        df["cleaned_posts"] = df["posts"].apply(simple_clean)
    
    # Remove empty rows after cleaning
    df = df[df["cleaned_posts"].str.len() > 10]
    logger.info(f"  Preprocessed {len(df)} samples")
    return df


# ── Vectorization ─────────────────────────────────────────
def build_tfidf_vectorizer() -> TfidfVectorizer:
    """
    Build TF-IDF vectorizer.
    
    WHY TF-IDF?
    Raw word counts favor long documents. TF-IDF normalizes by:
    - TF: How often does a word appear in THIS document?
    - IDF: How rare is the word across ALL documents?
    Words that are frequent in one doc but rare overall get high scores.
    
    WHY BIGRAMS?
    "not happy" has a very different meaning than "happy".
    Bigrams capture these phrase-level patterns.
    """
    return TfidfVectorizer(
        max_features=TFIDF_MAX_FEAT,
        ngram_range=TFIDF_NGRAM,
        sublinear_tf=True,   # Apply log normalization to TF
        min_df=2,            # Ignore terms appearing in < 2 documents
        max_df=0.95,         # Ignore terms in > 95% of documents
        strip_accents="unicode",
    )


# ── Model Definitions ─────────────────────────────────────
def get_models() -> Dict[str, Any]:
    """
    Return dictionary of models to compare.
    
    Each model has different strengths for text classification:
    - LogisticRegression: Fastest, most interpretable, good baseline
    - LinearSVC: Often best for high-dim sparse text (TF-IDF)
    - RandomForest: Ensemble, robust but slow on high-dim data
    - MultinomialNB: Fastest of all, requires non-negative features
    - XGBoost (optional): Often most accurate but slowest
    """
    models = {
        "LogisticRegression": LogisticRegression(
            max_iter=1000,
            C=1.0,
            solver="lbfgs",
            random_state=RANDOM_STATE,
            n_jobs=-1,
        ),
        "LinearSVC": LinearSVC(
            C=1.0,
            max_iter=2000,
            random_state=RANDOM_STATE,
        ),
        "RandomForest": RandomForestClassifier(
            n_estimators=100,
            max_depth=20,
            min_samples_split=5,
            random_state=RANDOM_STATE,
            n_jobs=-1,
        ),
        "NaiveBayes": MultinomialNB(alpha=0.1),
    }
    
    # Add XGBoost if installed
    try:
        from xgboost import XGBClassifier
        models["XGBoost"] = XGBClassifier(
            n_estimators=100,
            max_depth=6,
            learning_rate=0.1,
            use_label_encoder=False,
            eval_metric="mlogloss",
            random_state=RANDOM_STATE,
            n_jobs=-1,
        )
        logger.info("XGBoost available — included in comparison")
    except ImportError:
        logger.info("XGBoost not installed — skipping (pip install xgboost)")
    
    return models


# ── Training ──────────────────────────────────────────────
def train_and_compare(
    X_train: np.ndarray,
    X_test: np.ndarray,
    y_train: np.ndarray,
    y_test: np.ndarray,
) -> Tuple[str, Any, Dict]:
    """
    Train all models, compare by F1-macro, return the best.
    
    Returns:
        best_name: Name of the winning model
        best_model: Fitted sklearn estimator
        results: Dictionary of all model metrics
    """
    models = get_models()
    results = {}
    best_name = None
    best_score = -1.0
    best_model = None

    logger.info("\n" + "=" * 55)
    logger.info("  MODEL COMPARISON")
    logger.info("=" * 55)

    for name, model in models.items():
        logger.info(f"\n→ Training {name}...")
        start = time.time()
        
        model.fit(X_train, y_train)
        elapsed = time.time() - start
        
        y_pred = model.predict(X_test)
        acc    = accuracy_score(y_test, y_pred)
        f1     = f1_score(y_test, y_pred, average="macro")
        
        results[name] = {
            "accuracy"   : round(float(acc), 4),
            "f1_macro"   : round(float(f1), 4),
            "train_time" : round(elapsed, 2),
        }
        
        logger.info(f"  Accuracy  : {acc:.4f}")
        logger.info(f"  F1-macro  : {f1:.4f}")
        logger.info(f"  Time      : {elapsed:.2f}s")
        
        if f1 > best_score:
            best_score = f1
            best_name  = name
            best_model = model

    logger.info(f"\n🏆  Best model: {best_name} (F1={best_score:.4f})")
    return best_name, best_model, results


# ── Evaluation ────────────────────────────────────────────
def evaluate_best_model(
    model: Any,
    X_test: np.ndarray,
    y_test: np.ndarray,
    label_encoder: LabelEncoder,
) -> Dict:
    """
    Generate full evaluation report for the best model.
    
    Returns:
        Dictionary with classification_report and confusion_matrix
    """
    y_pred = model.predict(X_test)
    class_names = label_encoder.classes_.tolist()
    
    report = classification_report(
        y_test, y_pred,
        target_names=class_names,
        output_dict=True,
        zero_division=0,
    )
    
    cm = confusion_matrix(y_test, y_pred)
    
    return {
        "classification_report": report,
        "confusion_matrix"     : cm.tolist(),
        "class_names"          : class_names,
    }


# ── Save Artifacts ────────────────────────────────────────
def save_artifacts(
    model      : Any,
    vectorizer : TfidfVectorizer,
    label_enc  : LabelEncoder,
    model_name : str,
    results    : Dict,
    eval_data  : Dict,
    dataset_stats: Dict,
) -> None:
    """
    Persist all model artifacts to disk.
    
    Saved files:
    - model.joblib       : Best fitted sklearn model
    - vectorizer.joblib  : Fitted TF-IDF vectorizer
    - label_encoder.joblib: Label encoder (str ↔ int)
    - model_info.json    : Metadata, metrics, dataset stats
    """
    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
    
    joblib.dump(model,      ARTIFACTS_DIR / "model.joblib")
    joblib.dump(vectorizer, ARTIFACTS_DIR / "vectorizer.joblib")
    joblib.dump(label_enc,  ARTIFACTS_DIR / "label_encoder.joblib")
    
    model_info = {
        "model_name"             : model_name,
        "model_type"             : type(model).__name__,
        "mbti_classes"           : label_enc.classes_.tolist(),
        "num_classes"            : len(label_enc.classes_),
        "tfidf_vocab_size"       : len(vectorizer.vocabulary_),
        "model_comparison"       : results,
        "best_model_metrics"     : {
            "accuracy" : results[model_name]["accuracy"],
            "f1_macro" : results[model_name]["f1_macro"],
        },
        "classification_report"  : eval_data["classification_report"],
        "confusion_matrix"       : eval_data["confusion_matrix"],
        "class_names"            : eval_data["class_names"],
        "dataset_stats"          : dataset_stats,
    }
    
    with open(ARTIFACTS_DIR / "model_info.json", "w") as f:
        json.dump(model_info, f, indent=2)
    
    logger.info(f"\n✅ Artifacts saved to: {ARTIFACTS_DIR}/")
    logger.info("   model.joblib")
    logger.info("   vectorizer.joblib")
    logger.info("   label_encoder.joblib")
    logger.info("   model_info.json")


# ── Main Pipeline ─────────────────────────────────────────
def main() -> None:
    """Execute the complete ML training pipeline."""
    logger.info("\n" + "=" * 55)
    logger.info("  AI PERSONALITY PREDICTOR — TRAINING PIPELINE")
    logger.info("=" * 55)
    
    # Step 1: Generate dataset if not exists
    if not DATA_PATH.exists():
        logger.info("Dataset not found. Generating synthetic dataset...")
        import sys
        sys.path.insert(0, str(BASE_DIR.parent))
        from data.generate_dataset import generate_dataset
        generate_dataset()
    
    # Step 2: Load & clean data
    df = load_and_clean_data(DATA_PATH)
    
    # Step 3: Preprocess text
    df = preprocess_texts(df)
    
    # Step 4: Encode labels
    # LabelEncoder converts MBTI strings to integers
    # e.g. "INFJ" → 4, "INTJ" → 5, etc.
    label_encoder = LabelEncoder()
    y = label_encoder.fit_transform(df["type"])
    
    # Step 5: TF-IDF vectorization
    logger.info("\nFitting TF-IDF vectorizer...")
    vectorizer = build_tfidf_vectorizer()
    X = vectorizer.fit_transform(df["cleaned_posts"])
    logger.info(f"  Feature matrix shape: {X.shape}")
    logger.info(f"  Vocabulary size     : {len(vectorizer.vocabulary_)}")
    
    # Step 6: Stratified train/test split
    # Stratified = proportional class distribution in both sets
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
        stratify=y,  # ← KEY: maintains class balance
    )
    logger.info(f"\n  Train samples : {X_train.shape[0]}")
    logger.info(f"  Test samples  : {X_test.shape[0]}")
    
    # Step 7: Train & compare all models
    best_name, best_model, results = train_and_compare(
        X_train, X_test, y_train, y_test
    )
    
    # Step 8: Evaluate best model
    eval_data = evaluate_best_model(best_model, X_test, y_test, label_encoder)
    
    # Step 9: Collect dataset statistics
    dataset_stats = {
        "total_samples"     : int(len(df)),
        "train_samples"     : int(X_train.shape[0]),
        "test_samples"      : int(X_test.shape[0]),
        "num_classes"       : int(len(label_encoder.classes_)),
        "class_distribution": df["type"].value_counts().to_dict(),
        "avg_text_length"   : int(df["cleaned_posts"].str.len().mean()),
    }
    
    # Step 10: Save all artifacts
    save_artifacts(
        model=best_model,
        vectorizer=vectorizer,
        label_enc=label_encoder,
        model_name=best_name,
        results=results,
        eval_data=eval_data,
        dataset_stats=dataset_stats,
    )
    
    logger.info("\n🎉 Training complete!")
    logger.info(f"   Best model  : {best_name}")
    logger.info(f"   Accuracy    : {results[best_name]['accuracy']:.4f}")
    logger.info(f"   F1-macro    : {results[best_name]['f1_macro']:.4f}")


if __name__ == "__main__":
    main()
