"use client";

/**
 * PredictionForm.tsx
 * ===================
 * The main input form for personality prediction.
 * Supports both text input and file upload modes.
 * Handles validation, loading states, and error display.
 */

import { useState, useRef, useCallback } from "react";
import { motion, AnimatePresence } from "framer-motion";
import {
  FileText, Type, Upload, X, Zap, Loader2, AlertCircle, CheckCircle
} from "lucide-react";
import { InputMode, PredictResponse } from "@/types";
import { api, ApiError } from "@/lib/api";
import { savePredictionToHistory } from "@/lib/utils";

interface PredictionFormProps {
  onSuccess: (result: PredictResponse) => void;
}

const MIN_CHARS = 50;
const MAX_CHARS = 50_000;

export default function PredictionForm({ onSuccess }: PredictionFormProps) {
  const [mode,       setMode]       = useState<InputMode>("text");
  const [text,       setText]       = useState("");
  const [file,       setFile]       = useState<File | null>(null);
  const [loading,    setLoading]    = useState(false);
  const [error,      setError]      = useState<string | null>(null);
  const [isDragging, setIsDragging] = useState(false);
  const fileInputRef = useRef<HTMLInputElement>(null);

  const charCount = text.length;
  const wordCount = text.trim() ? text.trim().split(/\s+/).length : 0;
  const isTextValid = mode === "text"
    ? charCount >= MIN_CHARS && charCount <= MAX_CHARS
    : file !== null;

  const handleDrop = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    setIsDragging(false);
    const droppedFile = e.dataTransfer.files[0];
    if (droppedFile && droppedFile.name.endsWith(".txt")) {
      setFile(droppedFile);
      setError(null);
    } else {
      setError("Please drop a .txt file");
    }
  }, []);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!isTextValid || loading) return;

    setLoading(true);
    setError(null);

    try {
      let result: PredictResponse;

      if (mode === "text") {
        result = await api.predict(text);
        savePredictionToHistory(result, text);
      } else if (file) {
        result = await api.predictFile(file);
        savePredictionToHistory(result, file.name);
      } else {
        return;
      }

      onSuccess(result);
    } catch (err) {
      if (err instanceof ApiError) {
        setError(err.detail || err.message);
      } else if (err instanceof Error) {
        setError(err.message.includes("fetch")
          ? "Cannot connect to the API server. Make sure the backend is running."
          : err.message
        );
      } else {
        setError("An unexpected error occurred.");
      }
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="w-full max-w-3xl mx-auto space-y-5">
      {/* Mode Toggle */}
      <div className="glass-card p-1.5 flex rounded-xl">
        {(["text", "file"] as InputMode[]).map((m) => (
          <button
            key={m}
            type="button"
            onClick={() => { setMode(m); setError(null); }}
            className={`flex-1 flex items-center justify-center gap-2 py-2.5 rounded-lg text-sm font-semibold transition-all duration-300 ${
              mode === m
                ? "bg-gradient-to-r from-[#6c63ff] to-[#a855f7] text-white shadow-lg"
                : "text-white/50 hover:text-white"
            }`}
          >
            {m === "text" ? <Type size={15} /> : <Upload size={15} />}
            {m === "text" ? "Paste Text" : "Upload File"}
          </button>
        ))}
      </div>

      {/* Input Area */}
      <AnimatePresence mode="wait">
        {mode === "text" ? (
          <motion.div
            key="text"
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -10 }}
            transition={{ duration: 0.2 }}
          >
            <div className="glass-card overflow-hidden">
              <textarea
                id="personality-text-input"
                value={text}
                onChange={(e) => { setText(e.target.value); setError(null); }}
                placeholder="Paste your writing here — journal entries, forum posts, essays, social media posts, or any personal text that reflects how you think and express yourself...

The more text you provide, the more accurate the prediction will be. Aim for at least 200 words."
                rows={10}
                maxLength={MAX_CHARS}
                className="w-full bg-transparent text-white/80 placeholder-white/20 text-sm leading-relaxed p-5 resize-none outline-none focus:outline-none"
                disabled={loading}
              />
              {/* Character counter */}
              <div className="px-5 py-3 border-t border-white/[0.06] flex items-center justify-between">
                <div className="flex items-center gap-3 text-xs text-white/30">
                  <span>{charCount.toLocaleString()} chars</span>
                  <span>·</span>
                  <span>{wordCount.toLocaleString()} words</span>
                </div>
                <div className={`text-xs font-medium ${
                  charCount === 0 ? "text-white/20"
                  : charCount < MIN_CHARS ? "text-amber-400"
                  : "text-emerald-400"
                }`}>
                  {charCount === 0
                    ? `Min ${MIN_CHARS} characters required`
                    : charCount < MIN_CHARS
                    ? `${MIN_CHARS - charCount} more characters needed`
                    : <span className="flex items-center gap-1"><CheckCircle size={12} /> Good to go!</span>
                  }
                </div>
              </div>
            </div>
          </motion.div>
        ) : (
          <motion.div
            key="file"
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -10 }}
            transition={{ duration: 0.2 }}
          >
            {/* Drop Zone */}
            <div
              onDragOver={(e) => { e.preventDefault(); setIsDragging(true); }}
              onDragLeave={() => setIsDragging(false)}
              onDrop={handleDrop}
              onClick={() => !file && fileInputRef.current?.click()}
              className={`glass-card p-10 flex flex-col items-center gap-4 cursor-pointer transition-all duration-300 ${
                isDragging
                  ? "border-[#6c63ff] bg-[#6c63ff]/10 scale-[1.01]"
                  : file
                  ? "border-emerald-500/30 bg-emerald-500/5"
                  : "border-white/10 hover:border-white/20"
              }`}
            >
              <input
                ref={fileInputRef}
                type="file"
                accept=".txt"
                className="hidden"
                onChange={(e) => {
                  const f = e.target.files?.[0];
                  if (f) { setFile(f); setError(null); }
                }}
              />

              {file ? (
                <>
                  <div className="w-14 h-14 rounded-2xl bg-emerald-500/20 flex items-center justify-center">
                    <CheckCircle size={28} className="text-emerald-400" />
                  </div>
                  <div className="text-center">
                    <p className="font-semibold text-emerald-400">{file.name}</p>
                    <p className="text-sm text-white/40 mt-1">
                      {(file.size / 1024).toFixed(1)} KB
                    </p>
                  </div>
                  <button
                    type="button"
                    onClick={(e) => { e.stopPropagation(); setFile(null); }}
                    className="flex items-center gap-1.5 text-xs text-white/40 hover:text-red-400 transition-colors"
                  >
                    <X size={13} /> Remove file
                  </button>
                </>
              ) : (
                <>
                  <div className={`w-14 h-14 rounded-2xl flex items-center justify-center transition-all duration-300 ${
                    isDragging ? "bg-[#6c63ff]/30 scale-110" : "bg-white/5"
                  }`}>
                    <FileText size={28} className={isDragging ? "text-[#6c63ff]" : "text-white/30"} />
                  </div>
                  <div className="text-center">
                    <p className="text-white/60 font-medium">
                      {isDragging ? "Drop your file here!" : "Drop your .txt file here"}
                    </p>
                    <p className="text-sm text-white/30 mt-1">or click to browse</p>
                    <p className="text-xs text-white/20 mt-3">Supported: .txt · Max 5MB</p>
                  </div>
                </>
              )}
            </div>
          </motion.div>
        )}
      </AnimatePresence>

      {/* Error message */}
      <AnimatePresence>
        {error && (
          <motion.div
            initial={{ opacity: 0, y: -10 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -10 }}
            className="flex items-start gap-3 p-4 rounded-xl border border-red-500/20 bg-red-500/5"
          >
            <AlertCircle size={16} className="text-red-400 flex-shrink-0 mt-0.5" />
            <p className="text-sm text-red-300">{error}</p>
          </motion.div>
        )}
      </AnimatePresence>

      {/* Submit Button */}
      <motion.button
        type="submit"
        disabled={!isTextValid || loading}
        whileHover={{ scale: isTextValid && !loading ? 1.01 : 1 }}
        whileTap={{ scale: isTextValid && !loading ? 0.99 : 1 }}
        className="btn-primary w-full flex items-center justify-center gap-3 text-base py-4 disabled:opacity-40 disabled:cursor-not-allowed"
      >
        {loading ? (
          <>
            <Loader2 size={20} className="animate-spin" />
            Analyzing personality...
          </>
        ) : (
          <>
            <Zap size={20} />
            Predict My Personality
          </>
        )}
      </motion.button>

      <p className="text-center text-xs text-white/25">
        Your text is not stored. Predictions are for educational purposes only.
      </p>
    </form>
  );
}
