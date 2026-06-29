"use client";

/**
 * ConfidenceChart.tsx
 * ====================
 * Radial/gauge chart showing prediction confidence.
 * Uses animated SVG for maximum control and zero dependencies.
 */

import { useEffect, useRef } from "react";
import { motion, useInView, useMotionValue, useTransform, animate } from "framer-motion";
import { PredictResponse } from "@/types";
import { hexToRgb } from "@/lib/utils";

interface ConfidenceChartProps {
  result: PredictResponse;
}

function AnimatedCounter({
  value,
  suffix = "",
}: {
  value: number;
  suffix?: string;
}) {
  const count = useMotionValue(0);
  const rounded = useTransform(count, (v) => `${v.toFixed(1)}${suffix}`);
  const ref = useRef(null);
  const inView = useInView(ref, { once: true });

  useEffect(() => {
    if (inView) {
      const controls = animate(count, value, { duration: 1.5, ease: "easeOut" });
      return controls.stop;
    }
  }, [inView, count, value]);

  return <motion.span ref={ref}>{rounded}</motion.span>;
}

export default function ConfidenceChart({ result }: ConfidenceChartProps) {
  const { confidence, personality, predicted_type, top_3 } = result;
  const rgbColor = hexToRgb(personality.color);

  // SVG gauge parameters
  const RADIUS    = 80;
  const STROKE_W  = 14;
  const CX        = 110;
  const CY        = 110;
  const CIRCUM    = 2 * Math.PI * RADIUS;
  const HALF_C    = CIRCUM / 2; // We only use top half
  const filledLen = (confidence * HALF_C);

  return (
    <div className="glass-card p-6">
      <h3 className="text-base font-bold text-white mb-6">Confidence Overview</h3>

      <div className="flex flex-col sm:flex-row items-center gap-8">
        {/* Gauge SVG */}
        <div className="relative flex-shrink-0">
          <svg width={220} height={130} viewBox="0 0 220 130">
            {/* Background arc */}
            <path
              d={`M ${CX - RADIUS} ${CY} A ${RADIUS} ${RADIUS} 0 0 1 ${CX + RADIUS} ${CY}`}
              fill="none"
              stroke="rgba(255,255,255,0.06)"
              strokeWidth={STROKE_W}
              strokeLinecap="round"
            />
            {/* Gradient definition */}
            <defs>
              <linearGradient id="gaugeGrad" x1="0%" y1="0%" x2="100%" y2="0%">
                <stop offset="0%"   stopColor={personality.color} stopOpacity="0.7" />
                <stop offset="100%" stopColor={personality.color} />
              </linearGradient>
            </defs>
            {/* Filled arc */}
            <motion.path
              d={`M ${CX - RADIUS} ${CY} A ${RADIUS} ${RADIUS} 0 0 1 ${CX + RADIUS} ${CY}`}
              fill="none"
              stroke="url(#gaugeGrad)"
              strokeWidth={STROKE_W}
              strokeLinecap="round"
              strokeDasharray={`${HALF_C} ${CIRCUM}`}
              strokeDashoffset={0}
              initial={{ strokeDasharray: `0 ${CIRCUM}` }}
              animate={{ strokeDasharray: `${filledLen} ${CIRCUM}` }}
              transition={{ duration: 1.5, ease: "easeOut", delay: 0.3 }}
            />
            {/* Glow effect */}
            <motion.path
              d={`M ${CX - RADIUS} ${CY} A ${RADIUS} ${RADIUS} 0 0 1 ${CX + RADIUS} ${CY}`}
              fill="none"
              stroke={personality.color}
              strokeWidth={2}
              strokeLinecap="round"
              strokeDasharray={`${HALF_C} ${CIRCUM}`}
              initial={{ strokeDashoffset: HALF_C, strokeDasharray: `0 ${CIRCUM}`, opacity: 0.5 }}
              animate={{ strokeDasharray: `${filledLen} ${CIRCUM}`, opacity: 0.3 }}
              transition={{ duration: 1.5, ease: "easeOut", delay: 0.3 }}
              filter={`drop-shadow(0 0 6px ${personality.color})`}
            />
          </svg>

          {/* Center text */}
          <div className="absolute inset-0 flex flex-col items-center justify-end pb-2">
            <div
              className="text-3xl font-black"
              style={{ color: personality.color }}
            >
              <AnimatedCounter value={confidence * 100} suffix="%" />
            </div>
            <div className="text-xs text-white/40 mt-0.5">confidence</div>
          </div>
        </div>

        {/* Type Stats */}
        <div className="flex-1 w-full space-y-4">
          {top_3.map((t, idx) => (
            <div key={t.mbti_type}>
              <div className="flex items-center justify-between mb-1.5">
                <div className="flex items-center gap-2">
                  <span className="text-sm">{t.emoji}</span>
                  <span className="text-sm font-semibold text-white">
                    {t.mbti_type}
                  </span>
                  <span className="text-xs text-white/40">{t.name}</span>
                </div>
                <span className="text-sm font-bold" style={{ color: t.color }}>
                  {(t.probability * 100).toFixed(1)}%
                </span>
              </div>
              <div className="progress-bar">
                <motion.div
                  className="progress-fill"
                  style={{ background: idx === 0 ? `rgba(${hexToRgb(t.color)}, 0.9)` : `rgba(${hexToRgb(t.color)}, 0.5)` }}
                  initial={{ width: 0 }}
                  animate={{ width: `${t.probability * 100}%` }}
                  transition={{ duration: 1.2, delay: 0.2 + idx * 0.15, ease: "easeOut" }}
                />
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
