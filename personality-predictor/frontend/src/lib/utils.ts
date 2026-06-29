/**
 * utils.ts
 * =========
 * Utility functions used across the frontend.
 */

import { PredictResponse, PredictionHistoryItem } from "@/types";

// ── Prediction History (localStorage) ────────────────────
const HISTORY_KEY = "personality_prediction_history";
const MAX_HISTORY = 20;

/**
 * Save a prediction result to localStorage history.
 */
export function savePredictionToHistory(result: PredictResponse, textPreview: string): void {
  if (typeof window === "undefined") return;

  const item: PredictionHistoryItem = {
    id: crypto.randomUUID(),
    timestamp: new Date().toISOString(),
    text_preview: textPreview.slice(0, 100) + (textPreview.length > 100 ? "..." : ""),
    predicted_type: result.predicted_type,
    confidence: result.confidence,
    personality_name: result.personality.name,
    emoji: result.personality.emoji,
    color: result.personality.color,
  };

  const existing = getPredictionHistory();
  const updated = [item, ...existing].slice(0, MAX_HISTORY);
  localStorage.setItem(HISTORY_KEY, JSON.stringify(updated));
}

/**
 * Load prediction history from localStorage.
 */
export function getPredictionHistory(): PredictionHistoryItem[] {
  if (typeof window === "undefined") return [];
  try {
    const raw = localStorage.getItem(HISTORY_KEY);
    return raw ? JSON.parse(raw) : [];
  } catch {
    return [];
  }
}

/**
 * Clear all prediction history.
 */
export function clearPredictionHistory(): void {
  if (typeof window === "undefined") return;
  localStorage.removeItem(HISTORY_KEY);
}

/**
 * Delete a single prediction from history.
 */
export function deletePredictionFromHistory(id: string): void {
  if (typeof window === "undefined") return;
  const existing = getPredictionHistory();
  const updated = existing.filter((item) => item.id !== id);
  localStorage.setItem(HISTORY_KEY, JSON.stringify(updated));
}

// ── Copy to Clipboard ─────────────────────────────────────
/**
 * Copy text to clipboard and return success boolean.
 */
export async function copyToClipboard(text: string): Promise<boolean> {
  try {
    await navigator.clipboard.writeText(text);
    return true;
  } catch {
    // Fallback for older browsers
    const el = document.createElement("textarea");
    el.value = text;
    el.style.position = "absolute";
    el.style.left = "-9999px";
    document.body.appendChild(el);
    el.select();
    const success = document.execCommand("copy");
    document.body.removeChild(el);
    return success;
  }
}

// ── Share ─────────────────────────────────────────────────
/**
 * Share prediction result via Web Share API or clipboard fallback.
 */
export async function sharePrediction(result: PredictResponse): Promise<void> {
  const text = `I took the AI Personality Predictor test!\n\n` +
    `🧠 My type: ${result.predicted_type} — ${result.personality.name}\n` +
    `"${result.personality.tagline}"\n` +
    `Confidence: ${result.confidence_pct}\n\n` +
    `Try it yourself at: ${window.location.origin}`;

  if (navigator.share) {
    await navigator.share({ title: "My Personality Type", text });
  } else {
    await copyToClipboard(text);
  }
}

// ── Format Prediction Result for Copy ─────────────────────
export function formatResultForCopy(result: PredictResponse): string {
  const { predicted_type, personality, confidence_pct, top_3 } = result;
  return [
    `=== AI PERSONALITY PREDICTION ===`,
    ``,
    `Type: ${predicted_type} — ${personality.name}`,
    `"${personality.tagline}"`,
    `Confidence: ${confidence_pct}`,
    ``,
    `Description:`,
    personality.description,
    ``,
    `Top 3 Possible Types:`,
    ...top_3.map(t => `  ${t.rank}. ${t.mbti_type} (${(t.probability * 100).toFixed(1)}%)`),
    ``,
    `Strengths: ${personality.strengths.join(", ")}`,
    ``,
    `Suitable Careers: ${personality.careers.join(", ")}`,
    ``,
    `⚠️ For educational purposes only.`,
  ].join("\n");
}

// ── Formatters ────────────────────────────────────────────
export function formatDate(isoString: string): string {
  return new Date(isoString).toLocaleDateString("en-US", {
    year: "numeric",
    month: "short",
    day: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  });
}

export function formatPercentage(value: number, decimals = 1): string {
  return `${(value * 100).toFixed(decimals)}%`;
}

// ── MBTI Dimensions ───────────────────────────────────────
export function getMBTIDimensions(type: string): {
  ei: string;
  sn: string;
  tf: string;
  jp: string;
} {
  return {
    ei: type[0] === "E" ? "Extraverted" : "Introverted",
    sn: type[1] === "N" ? "Intuitive" : "Sensing",
    tf: type[2] === "T" ? "Thinking" : "Feeling",
    jp: type[3] === "J" ? "Judging" : "Perceiving",
  };
}

// ── MBTI group categorization ─────────────────────────────
export function getMBTIGroup(type: string): string {
  const groups: Record<string, string[]> = {
    "Analysts (NT)": ["INTJ", "INTP", "ENTJ", "ENTP"],
    "Diplomats (NF)": ["INFJ", "INFP", "ENFJ", "ENFP"],
    "Sentinels (SJ)": ["ISTJ", "ISFJ", "ESTJ", "ESFJ"],
    "Explorers (SP)": ["ISTP", "ISFP", "ESTP", "ESFP"],
  };
  for (const [group, types] of Object.entries(groups)) {
    if (types.includes(type)) return group;
  }
  return "Unknown";
}

// ── Color utilities ───────────────────────────────────────
export function hexToRgb(hex: string): string {
  const result = /^#?([a-f\d]{2})([a-f\d]{2})([a-f\d]{2})$/i.exec(hex);
  if (!result) return "0, 0, 0";
  return `${parseInt(result[1], 16)}, ${parseInt(result[2], 16)}, ${parseInt(result[3], 16)}`;
}
