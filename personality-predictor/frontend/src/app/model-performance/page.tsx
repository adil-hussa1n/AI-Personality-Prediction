"use client";

/**
 * Model Performance Page (/model-performance)
 * ============================================
 * Displays model metrics, confusion matrix, dataset stats, and
 * model comparison chart. Data is fetched from the FastAPI backend.
 */

import { useEffect, useState } from "react";
import { motion } from "framer-motion";
import dynamic from "next/dynamic";
import { BarChart3, Database, Cpu, Target, AlertCircle, Loader2 } from "lucide-react";
import { api } from "@/lib/api";
import { ModelInfo } from "@/types";
import { formatPercentage } from "@/lib/utils";

const Plot = dynamic(() => import("react-plotly.js"), {
  ssr: false,
  loading: () => <div className="h-72 shimmer rounded-xl" />,
});

const fadeUp = { hidden: { opacity: 0, y: 20 }, visible: { opacity: 1, y: 0 } };

export default function ModelPerformancePage() {
  const [modelInfo, setModelInfo] = useState<ModelInfo | null>(null);
  const [loading,   setLoading]   = useState(true);
  const [error,     setError]     = useState<string | null>(null);

  useEffect(() => {
    api.getModelInfo()
      .then(setModelInfo)
      .catch((e) => setError(e.detail || "Could not load model info. Is the backend running?"))
      .finally(() => setLoading(false));
  }, []);

  if (loading) {
    return (
      <div className="min-h-screen pt-28 flex items-center justify-center">
        <div className="text-center space-y-4">
          <Loader2 size={48} className="animate-spin text-[#6c63ff] mx-auto" />
          <p className="text-white/50">Loading model metrics...</p>
        </div>
      </div>
    );
  }

  if (error || !modelInfo) {
    return (
      <div className="min-h-screen pt-28 flex items-center justify-center">
        <div className="glass-card p-8 max-w-md text-center space-y-4">
          <AlertCircle size={40} className="text-amber-400 mx-auto" />
          <h2 className="text-xl font-bold text-white">Model Not Available</h2>
          <p className="text-white/50 text-sm">{error}</p>
          <div className="text-xs text-white/30 bg-white/5 rounded-lg p-3 text-left font-mono">
            <p>1. cd personality-predictor</p>
            <p>2. python data/generate_dataset.py</p>
            <p>3. python model/train.py</p>
            <p>4. cd backend && uvicorn app.main:app</p>
          </div>
        </div>
      </div>
    );
  }

  const { best_model_metrics, model_comparison, dataset_stats, confusion_matrix, class_names } = modelInfo;

  // Build model comparison chart data
  const modelNames   = Object.keys(model_comparison);
  const f1Scores     = modelNames.map((m) => model_comparison[m].f1_macro);
  const accuracies   = modelNames.map((m) => model_comparison[m].accuracy);

  const comparisonData: Plotly.Data[] = [
    {
      name: "F1-Macro",
      type: "bar",
      x: modelNames,
      y: f1Scores.map((v) => v * 100),
      marker: { color: "rgba(108, 99, 255, 0.8)" },
      text: f1Scores.map((v) => `${(v * 100).toFixed(1)}%`),
      textposition: "outside",
    },
    {
      name: "Accuracy",
      type: "bar",
      x: modelNames,
      y: accuracies.map((v) => v * 100),
      marker: { color: "rgba(168, 85, 247, 0.6)" },
      text: accuracies.map((v) => `${(v * 100).toFixed(1)}%`),
      textposition: "outside",
    },
  ];

  const chartLayout: Partial<Plotly.Layout> = {
    paper_bgcolor: "rgba(0,0,0,0)",
    plot_bgcolor: "rgba(0,0,0,0)",
    font: { color: "rgba(255,255,255,0.7)", family: "Inter" },
    margin: { t: 30, r: 20, b: 60, l: 50 },
    xaxis: { gridcolor: "rgba(255,255,255,0.04)", tickangle: -20 },
    yaxis: { gridcolor: "rgba(255,255,255,0.06)", ticksuffix: "%" },
    legend: { orientation: "h", y: -0.15 },
    barmode: "group",
    hoverlabel: { bgcolor: "#1e1e2a", bordercolor: "rgba(255,255,255,0.1)", font: { color: "white" } },
    height: 280,
  };

  // Confusion matrix heatmap
  const cmData: Plotly.Data[] = [
    {
      type: "heatmap",
      z: confusion_matrix,
      x: class_names,
      y: class_names,
      colorscale: [[0, "#0a0a0f"], [1, "#6c63ff"]],
      showscale: true,
      hovertemplate: "Actual: %{y}<br>Predicted: %{x}<br>Count: %{z}<extra></extra>",
    } as Plotly.Data,
  ];

  const cmLayout: Partial<Plotly.Layout> = {
    paper_bgcolor: "rgba(0,0,0,0)",
    plot_bgcolor: "rgba(0,0,0,0)",
    font: { color: "rgba(255,255,255,0.6)", size: 9, family: "Inter" },
    margin: { t: 20, r: 60, b: 80, l: 80 },
    xaxis: { title: { text: "Predicted" }, tickangle: -45, tickfont: { size: 9 } },
    yaxis: { title: { text: "Actual" },    tickfont: { size: 9 } },
    height: 420,
  };

  return (
    <div className="relative pt-28 pb-20">
      <div className="fixed inset-0 bg-grid pointer-events-none opacity-40" />

      <div className="container-app relative z-10 space-y-8">
        {/* Header */}
        <motion.div initial="hidden" animate="visible" variants={{ visible: { transition: { staggerChildren: 0.1 } } }}>
          <motion.h1 variants={fadeUp} className="text-4xl font-black text-white mb-2">
            Model <span className="gradient-text">Performance</span>
          </motion.h1>
          <motion.p variants={fadeUp} className="text-white/50">
            Training metrics, model comparison, and dataset statistics
          </motion.p>
        </motion.div>

        {/* Summary Cards */}
        <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
          {[
            { label: "Best Model",   value: modelInfo.model_name,                          icon: Cpu,      color: "#6C63FF" },
            { label: "Accuracy",     value: formatPercentage(best_model_metrics.accuracy), icon: Target,   color: "#a855f7" },
            { label: "F1-Macro",     value: formatPercentage(best_model_metrics.f1_macro), icon: BarChart3, color: "#ec4899" },
            { label: "Training Set", value: `${dataset_stats.train_samples?.toLocaleString() || "N/A"}`,    icon: Database, color: "#10b981" },
          ].map((card, i) => {
            const Icon = card.icon;
            return (
              <motion.div
                key={card.label}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: i * 0.1 }}
                className="glass-card p-5"
                style={{ borderColor: `${card.color}20` }}
              >
                <div className="flex items-start gap-3">
                  <div className="w-10 h-10 rounded-lg flex items-center justify-center flex-shrink-0"
                       style={{ background: `${card.color}15` }}>
                    <Icon size={18} style={{ color: card.color }} />
                  </div>
                  <div className="min-w-0 flex-1">
                    <div className={`font-black text-white tracking-tight leading-tight ${
                      card.value.length > 15
                        ? "text-base sm:text-lg md:text-xl break-words"
                        : card.value.length > 10
                          ? "text-lg sm:text-xl md:text-2xl break-words"
                          : "text-2xl"
                    }`}>
                      {card.value}
                    </div>
                    <div className="text-xs text-white/40 mt-1">{card.label}</div>
                  </div>
                </div>
              </motion.div>
            );
          })}
        </div>

        {/* Model Comparison Chart */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3 }}
          className="glass-card p-6"
        >
          <h2 className="text-lg font-bold text-white mb-4">Model Comparison (Accuracy vs F1-Macro)</h2>
          <Plot
            data={comparisonData}
            layout={chartLayout}
            config={{ displayModeBar: false, responsive: true }}
            className="w-full"
            style={{ width: "100%" }}
          />
        </motion.div>

        {/* Dataset Stats + Classification Report */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {/* Dataset Stats */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.35 }}
            className="glass-card p-6"
          >
            <h2 className="text-lg font-bold text-white mb-4">Dataset Statistics</h2>
            <div className="space-y-3">
              {[
                { label: "Total Samples",        value: dataset_stats.total_samples?.toLocaleString() },
                { label: "Training Samples",     value: dataset_stats.train_samples?.toLocaleString() },
                { label: "Test Samples",         value: dataset_stats.test_samples?.toLocaleString() },
                { label: "Number of Classes",    value: dataset_stats.num_classes },
                { label: "Avg Text Length",      value: `${dataset_stats.avg_text_length} chars` },
                { label: "TF-IDF Vocabulary",    value: modelInfo.tfidf_vocab_size?.toLocaleString() },
              ].map((row) => (
                <div key={row.label} className="flex items-center justify-between py-2 border-b border-white/[0.05] last:border-0">
                  <span className="text-sm text-white/50">{row.label}</span>
                  <span className="text-sm font-bold text-white">{row.value}</span>
                </div>
              ))}
            </div>
          </motion.div>

          {/* Per-class F1 scores */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.4 }}
            className="glass-card p-6"
          >
            <h2 className="text-lg font-bold text-white mb-4">Per-Class F1 Scores</h2>
            <div className="space-y-2 max-h-72 overflow-y-auto pr-1">
              {class_names.map((cls) => {
                const metrics = modelInfo.classification_report[cls];
                if (!metrics || !metrics["f1-score"]) return null;
                const f1 = metrics["f1-score"] as number;
                return (
                  <div key={cls}>
                    <div className="flex justify-between text-xs mb-1">
                      <span className="text-white/70 font-medium">{cls}</span>
                      <span className="text-white/50">{(f1 * 100).toFixed(1)}%</span>
                    </div>
                    <div className="progress-bar h-[5px]">
                      <motion.div
                        className="progress-fill"
                        initial={{ width: 0 }}
                        animate={{ width: `${f1 * 100}%` }}
                        transition={{ duration: 0.8, delay: 0.1 }}
                      />
                    </div>
                  </div>
                );
              })}
            </div>
          </motion.div>
        </div>

        {/* Confusion Matrix */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.45 }}
          className="glass-card p-6"
        >
          <h2 className="text-lg font-bold text-white mb-2">Confusion Matrix</h2>
          <p className="text-xs text-white/30 mb-4">
            Each cell shows how many test samples of the actual type (row) were predicted as each type (column).
            Dark = 0, Purple = high count. Diagonal = correct predictions.
          </p>
          <Plot
            data={cmData}
            layout={cmLayout}
            config={{ displayModeBar: false, responsive: true }}
            className="w-full"
            style={{ width: "100%" }}
          />
        </motion.div>
      </div>
    </div>
  );
}
