/**
 * types/index.ts
 * ===============
 * Centralized TypeScript type definitions for the entire frontend.
 * These mirror the Pydantic schemas in the FastAPI backend.
 */

// ── Book Recommendation ───────────────────────────────────
export interface BookRecommendation {
  title: string;
  author: string;
}

// ── Personality Type ──────────────────────────────────────
export interface PersonalityType {
  mbti_type: string;
  name: string;
  tagline: string;
  description: string;
  strengths: string[];
  weaknesses: string[];
  careers: string[];
  communication_style: string;
  learning_style: string;
  leadership_style: string;
  famous_people: string[];
  suggested_books: BookRecommendation[];
  growth_suggestions: string[];
  color: string;
  emoji: string;
}

// ── Top Prediction ────────────────────────────────────────
export interface TopPrediction {
  rank: number;
  mbti_type: string;
  probability: number;
  name: string;
  emoji: string;
  color: string;
}

// ── Prediction Response ───────────────────────────────────
export interface PredictResponse {
  predicted_type: string;
  confidence: number;
  confidence_pct: string;
  all_probabilities: Record<string, number>;
  top_3: TopPrediction[];
  personality: PersonalityType;
  text_length: number;
  word_count: number;
  model_used: string;
  disclaimer: string;
}

// ── Batch Prediction ──────────────────────────────────────
export interface BatchPredictItem {
  index: number;
  predicted_type: string;
  confidence: number;
  top_3: TopPrediction[];
}

export interface BatchPredictResponse {
  results: BatchPredictItem[];
  total_count: number;
  model_used: string;
}

// ── Model Info ────────────────────────────────────────────
export interface ModelComparison {
  accuracy: number;
  f1_macro: number;
  train_time: number;
}

export interface DatasetStats {
  total_samples: number;
  train_samples: number;
  test_samples: number;
  num_classes: number;
  class_distribution: Record<string, number>;
  avg_text_length: number;
}

export interface ModelInfo {
  model_name: string;
  model_type: string;
  mbti_classes: string[];
  num_classes: number;
  tfidf_vocab_size: number;
  best_model_metrics: {
    accuracy: number;
    f1_macro: number;
  };
  model_comparison: Record<string, ModelComparison>;
  classification_report: Record<string, any>;
  confusion_matrix: number[][];
  class_names: string[];
  dataset_stats: DatasetStats;
}

// ── Health Check ──────────────────────────────────────────
export interface HealthResponse {
  status: string;
  environment: string;
  model_loaded: boolean;
  version: string;
}

// ── Prediction History (localStorage) ────────────────────
export interface PredictionHistoryItem {
  id: string;
  timestamp: string;
  text_preview: string;
  predicted_type: string;
  confidence: number;
  personality_name: string;
  emoji: string;
  color: string;
}

// ── UI State ──────────────────────────────────────────────
export type InputMode = "text" | "file";
export type Theme = "dark" | "light";
export type LoadingState = "idle" | "loading" | "success" | "error";
