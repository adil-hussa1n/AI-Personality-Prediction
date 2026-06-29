/**
 * api.ts
 * =======
 * Centralized API service layer for all backend communication.
 *
 * WHY A SERVICE LAYER?
 * - Single place to change the API URL (environment variable)
 * - Consistent error handling across all API calls
 * - Easy to mock in tests
 * - Type-safe responses via TypeScript generics
 */

import {
  BatchPredictResponse,
  HealthResponse,
  ModelInfo,
  PredictResponse,
} from "@/types";

// ── Base URL ──────────────────────────────────────────────
// In development: http://localhost:8000
// In production: Your Render backend URL
const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

const API_V1 = `${API_BASE_URL}/api/v1`;

// ── Custom Error Class ────────────────────────────────────
export class ApiError extends Error {
  constructor(
    public status: number,
    message: string,
    public detail?: string
  ) {
    super(message);
    this.name = "ApiError";
  }
}

// ── Generic fetch wrapper ─────────────────────────────────
async function apiFetch<T>(
  url: string,
  options?: RequestInit
): Promise<T> {
  const response = await fetch(url, {
    headers: {
      "Content-Type": "application/json",
      ...options?.headers,
    },
    ...options,
  });

  if (!response.ok) {
    let errorDetail = "";
    try {
      const errorBody = await response.json();
      errorDetail = errorBody.detail || errorBody.message || "";
    } catch {
      errorDetail = response.statusText;
    }

    throw new ApiError(
      response.status,
      `API Error ${response.status}: ${errorDetail}`,
      errorDetail
    );
  }

  return response.json() as Promise<T>;
}

// ── API Service ───────────────────────────────────────────
export const api = {
  /**
   * Predict personality type from text input.
   * POST /api/v1/predict/
   */
  predict: async (text: string): Promise<PredictResponse> => {
    return apiFetch<PredictResponse>(`${API_V1}/predict/`, {
      method: "POST",
      body: JSON.stringify({ text }),
    });
  },

  /**
   * Predict personality from a .txt file.
   * POST /api/v1/predict/file
   */
  predictFile: async (file: File): Promise<PredictResponse> => {
    const formData = new FormData();
    formData.append("file", file);

    const response = await fetch(`${API_V1}/predict/file`, {
      method: "POST",
      body: formData,
      // Note: Don't set Content-Type header — browser sets it with boundary for multipart
    });

    if (!response.ok) {
      let errorDetail = "";
      try {
        const errorBody = await response.json();
        errorDetail = errorBody.detail || "";
      } catch {
        errorDetail = response.statusText;
      }
      throw new ApiError(response.status, `File upload failed: ${errorDetail}`, errorDetail);
    }

    return response.json() as Promise<PredictResponse>;
  },

  /**
   * Batch predict from multiple texts.
   * POST /api/v1/predict/batch
   */
  predictBatch: async (texts: string[]): Promise<BatchPredictResponse> => {
    return apiFetch<BatchPredictResponse>(`${API_V1}/predict/batch`, {
      method: "POST",
      body: JSON.stringify({ texts }),
    });
  },

  /**
   * Get model information and metrics.
   * GET /api/v1/admin/model-info
   */
  getModelInfo: async (): Promise<ModelInfo> => {
    return apiFetch<ModelInfo>(`${API_V1}/admin/model-info`);
  },

  /**
   * Health check.
   * GET /health
   */
  health: async (): Promise<HealthResponse> => {
    return apiFetch<HealthResponse>(`${API_BASE_URL}/health`);
  },
};
