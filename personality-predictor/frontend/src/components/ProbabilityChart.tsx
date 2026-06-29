"use client";

/**
 * ProbabilityChart.tsx
 * =====================
 * Interactive Plotly bar chart showing prediction probabilities
 * for all 16 MBTI types.
 *
 * WHY PLOTLY?
 * - Interactive (hover, zoom, pan)
 * - Beautiful, customizable styling
 * - Works great with dark themes
 * - No server-side rendering issues (dynamic import)
 */

import dynamic from "next/dynamic";
import { useMemo } from "react";
import { PredictResponse } from "@/types";

// Dynamic import to prevent SSR issues with Plotly
const Plot = dynamic(() => import("react-plotly.js"), {
  ssr: false,
  loading: () => (
    <div className="h-80 flex items-center justify-center">
      <div className="shimmer rounded-xl w-full h-full" />
    </div>
  ),
});

interface ProbabilityChartProps {
  result: PredictResponse;
}

export default function ProbabilityChart({ result }: ProbabilityChartProps) {
  const { all_probabilities, predicted_type, personality } = result;

  // Sort by probability descending
  const sorted = useMemo(
    () =>
      Object.entries(all_probabilities)
        .sort(([, a], [, b]) => b - a),
    [all_probabilities]
  );

  const labels  = sorted.map(([type]) => type);
  const values  = sorted.map(([, prob]) => prob * 100);
  const colors  = sorted.map(([type]) =>
    type === predicted_type
      ? personality.color
      : "rgba(255,255,255,0.12)"
  );

  const data: Plotly.Data[] = [
    {
      type: "bar",
      x: labels,
      y: values,
      marker: {
        color: colors,
        line: {
          color: sorted.map(([type]) =>
            type === predicted_type
              ? personality.color
              : "rgba(255,255,255,0.05)"
          ),
          width: 1,
        },
        opacity: 0.9,
      },
      hovertemplate: "<b>%{x}</b><br>Probability: %{y:.2f}%<extra></extra>",
      texttemplate: "%{y:.1f}%",
      textposition: "outside",
      textfont: { color: "rgba(255,255,255,0.6)", size: 10 },
    },
  ];

  const layout: Partial<Plotly.Layout> = {
    paper_bgcolor: "rgba(0,0,0,0)",
    plot_bgcolor: "rgba(0,0,0,0)",
    font: { color: "rgba(255,255,255,0.7)", family: "Inter, sans-serif", size: 11 },
    margin: { t: 20, r: 20, b: 80, l: 50 },
    xaxis: {
      gridcolor: "rgba(255,255,255,0.04)",
      tickangle: -45,
      tickfont: { size: 10 },
    },
    yaxis: {
      gridcolor: "rgba(255,255,255,0.06)",
      tickformat: ".1f",
      ticksuffix: "%",
      title: { text: "Probability (%)", font: { size: 11 } },
      range: [0, Math.max(...values) * 1.2],
    },
    hoverlabel: {
      bgcolor: "#1e1e2a",
      bordercolor: "rgba(255,255,255,0.1)",
      font: { color: "white" },
    },
    bargap: 0.25,
    height: 320,
  };

  return (
    <div className="glass-card p-6">
      <h3 className="text-base font-bold text-white mb-4">
        Prediction Probabilities — All 16 Types
      </h3>
      <Plot
        data={data}
        layout={layout}
        config={{ displayModeBar: false, responsive: true }}
        className="w-full"
        style={{ width: "100%" }}
      />
      <p className="text-xs text-white/30 mt-2 text-center">
        Highlighted bar = predicted type. Hover for exact values.
      </p>
    </div>
  );
}
