"use client";

/**
 * Predict Page (/predict)
 * ========================
 * The main prediction interface.
 * Shows the input form, then results (PersonalityCard + charts) on success.
 */

import { useState, useRef } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { ArrowLeft, History, Clock, Trash2 } from "lucide-react";
import { PredictResponse } from "@/types";
import PredictionForm from "@/components/PredictionForm";
import PersonalityCard from "@/components/PersonalityCard";
import ConfidenceChart from "@/components/ConfidenceChart";
import ProbabilityChart from "@/components/ProbabilityChart";
import {
  getPredictionHistory, clearPredictionHistory, formatDate
} from "@/lib/utils";
import type { Metadata } from "next";

export default function PredictPage() {
  const [result,       setResult]       = useState<PredictResponse | null>(null);
  const [showHistory,  setShowHistory]  = useState(false);
  const [history,      setHistory]      = useState(() => getPredictionHistory());
  const resultRef = useRef<HTMLDivElement>(null);

  const handleSuccess = (res: PredictResponse) => {
    setResult(res);
    setHistory(getPredictionHistory());
    // Scroll to results
    setTimeout(() => {
      resultRef.current?.scrollIntoView({ behavior: "smooth", block: "start" });
    }, 100);
  };

  const handleReset = () => {
    setResult(null);
    window.scrollTo({ top: 0, behavior: "smooth" });
  };

  const handleClearHistory = () => {
    clearPredictionHistory();
    setHistory([]);
  };

  return (
    <div className="relative min-h-screen pt-28 pb-20">
      <div className="fixed inset-0 bg-grid pointer-events-none opacity-50" />

      <div className="container-app relative z-10">
        {/* Header */}
        <div className="flex items-center justify-between mb-10">
          <div>
            <h1 className="text-3xl lg:text-4xl font-black text-white">
              Personality <span className="gradient-text">Predictor</span>
            </h1>
            <p className="text-white/50 mt-2 text-sm">
              Paste your text or upload a file to discover your MBTI type
            </p>
          </div>

          <div className="flex items-center gap-3">
            {result && (
              <button
                onClick={handleReset}
                className="btn-secondary flex items-center gap-2 text-sm py-2 px-4"
              >
                <ArrowLeft size={15} />
                New Prediction
              </button>
            )}
            <button
              onClick={() => setShowHistory(!showHistory)}
              className="btn-secondary flex items-center gap-2 text-sm py-2 px-4"
            >
              <History size={15} />
              History ({history.length})
            </button>
          </div>
        </div>

        {/* History Panel */}
        <AnimatePresence>
          {showHistory && history.length > 0 && (
            <motion.div
              initial={{ opacity: 0, height: 0 }}
              animate={{ opacity: 1, height: "auto" }}
              exit={{ opacity: 0, height: 0 }}
              className="glass-card p-5 mb-8 overflow-hidden"
            >
              <div className="flex items-center justify-between mb-4">
                <h3 className="text-sm font-bold text-white/80">Prediction History</h3>
                <button
                  onClick={handleClearHistory}
                  className="flex items-center gap-1.5 text-xs text-red-400/60 hover:text-red-400 transition-colors"
                >
                  <Trash2 size={12} />
                  Clear all
                </button>
              </div>
              <div className="space-y-2 max-h-64 overflow-y-auto">
                {history.map((item) => (
                  <div
                    key={item.id}
                    className="flex items-center gap-3 p-3 rounded-lg border border-white/[0.06] hover:border-white/10 transition-colors"
                  >
                    <span className="text-xl flex-shrink-0">{item.emoji}</span>
                    <div className="flex-1 min-w-0">
                      <div className="flex items-center gap-2">
                        <span className="text-sm font-bold text-white">{item.predicted_type}</span>
                        <span className="text-xs text-white/40">{item.personality_name}</span>
                      </div>
                      <p className="text-xs text-white/30 truncate">{item.text_preview}</p>
                    </div>
                    <div className="flex items-center gap-1.5 text-xs text-white/30 flex-shrink-0">
                      <Clock size={11} />
                      {formatDate(item.timestamp)}
                    </div>
                  </div>
                ))}
              </div>
            </motion.div>
          )}
          {showHistory && history.length === 0 && (
            <motion.div
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              className="glass-card p-6 mb-8 text-center text-white/40 text-sm"
            >
              No prediction history yet. Make your first prediction!
            </motion.div>
          )}
        </AnimatePresence>

        {/* Main Content */}
        <AnimatePresence mode="wait">
          {!result ? (
            <motion.div
              key="form"
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: -20 }}
              transition={{ duration: 0.3 }}
            >
              {/* Tips */}
              <div className="glass-card p-5 mb-6 flex items-start gap-4">
                <div className="text-2xl flex-shrink-0">💡</div>
                <div className="text-sm text-white/60 space-y-1">
                  <p className="font-semibold text-white/80">Tips for better predictions:</p>
                  <p>• Use personal writing — journal entries, forum posts, essays, messages</p>
                  <p>• More text = more accurate prediction (aim for 200+ words)</p>
                  <p>• Your natural, uncensored writing style gives the best results</p>
                </div>
              </div>

              <PredictionForm onSuccess={handleSuccess} />
            </motion.div>
          ) : (
            <motion.div
              key="results"
              ref={resultRef}
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              exit={{ opacity: 0 }}
              transition={{ duration: 0.3 }}
              className="space-y-6"
            >
              {/* Charts row */}
              <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                <ConfidenceChart result={result} />
                <ProbabilityChart result={result} />
              </div>

              {/* Full personality card */}
              <PersonalityCard result={result} />
            </motion.div>
          )}
        </AnimatePresence>
      </div>
    </div>
  );
}
