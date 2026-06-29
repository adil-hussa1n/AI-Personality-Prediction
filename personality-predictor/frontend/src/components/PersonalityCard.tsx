"use client";

/**
 * PersonalityCard.tsx
 * ====================
 * The main results card displayed after a successful prediction.
 * Shows the personality type, confidence, description, strengths,
 * weaknesses, careers, books, famous people, and growth suggestions.
 *
 * Uses Framer Motion for entrance animations and tab switching.
 */

import { useState } from "react";
import { motion, AnimatePresence } from "framer-motion";
import {
  BookOpen, Briefcase, MessageCircle, Star, TrendingUp,
  Users, Zap, AlertTriangle, Lightbulb, Copy, Share2, Download, CheckCircle
} from "lucide-react";
import { PredictResponse } from "@/types";
import {
  copyToClipboard, formatResultForCopy, sharePrediction,
  getMBTIDimensions, getMBTIGroup, hexToRgb
} from "@/lib/utils";

interface PersonalityCardProps {
  result: PredictResponse;
  onExportPDF?: () => void;
}

type Tab = "overview" | "career" | "communication" | "books" | "growth";

const tabs: { id: Tab; label: string; icon: typeof Star }[] = [
  { id: "overview",      label: "Overview",       icon: Star          },
  { id: "career",        label: "Career",          icon: Briefcase     },
  { id: "communication", label: "Communication",   icon: MessageCircle },
  { id: "books",         label: "Books",           icon: BookOpen      },
  { id: "growth",        label: "Growth",          icon: TrendingUp    },
];

export default function PersonalityCard({ result, onExportPDF }: PersonalityCardProps) {
  const [activeTab, setActiveTab] = useState<Tab>("overview");
  const [copied,    setCopied]    = useState(false);

  const { personality, predicted_type, confidence_pct, top_3 } = result;
  const dimensions = getMBTIDimensions(predicted_type);
  const group      = getMBTIGroup(predicted_type);
  const rgbColor   = hexToRgb(personality.color);

  const handleCopy = async () => {
    await copyToClipboard(formatResultForCopy(result));
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  const handleShare = async () => {
    await sharePrediction(result);
  };

  return (
    <motion.div
      id="prediction-result"
      initial={{ opacity: 0, y: 40 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.6, ease: "easeOut" }}
      className="w-full max-w-4xl mx-auto"
    >
      {/* Header Card */}
      <div
        className="glass-card p-8 mb-6 relative overflow-hidden"
        style={{
          boxShadow: `0 0 80px rgba(${rgbColor}, 0.2), 0 0 0 1px rgba(${rgbColor}, 0.15)`,
          borderColor: `rgba(${rgbColor}, 0.3)`,
        }}
      >
        {/* Ambient glow background */}
        <div
          className="absolute -top-20 -right-20 w-72 h-72 rounded-full blur-3xl opacity-20 pointer-events-none"
          style={{ background: personality.color }}
        />

        <div className="relative z-10">
          {/* Top row: emoji + type + confidence */}
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-6 mb-6">
            <div className="flex items-center gap-4">
              <motion.div
                initial={{ scale: 0, rotate: -180 }}
                animate={{ scale: 1, rotate: 0 }}
                transition={{ type: "spring", stiffness: 200, damping: 15, delay: 0.2 }}
                className="text-6xl"
              >
                {personality.emoji}
              </motion.div>
              <div>
                <div className="flex items-center gap-2 mb-1">
                  <span
                    className="text-xs font-bold tracking-widest uppercase px-2.5 py-1 rounded-full border"
                    style={{
                      color: personality.color,
                      borderColor: `rgba(${rgbColor}, 0.4)`,
                      background: `rgba(${rgbColor}, 0.1)`,
                    }}
                  >
                    {group}
                  </span>
                </div>
                <h2 className="text-4xl font-black text-white">{predicted_type}</h2>
                <p className="text-xl font-semibold" style={{ color: personality.color }}>
                  {personality.name}
                </p>
              </div>
            </div>

            {/* Confidence */}
            <div className="text-center sm:text-right">
              <div className="text-4xl font-black" style={{ color: personality.color }}>
                {confidence_pct}
              </div>
              <div className="text-sm text-white/50">Confidence</div>
              <div className="text-xs text-white/30 mt-1">Model: {result.model_used}</div>
            </div>
          </div>

          {/* Tagline */}
          <p className="text-white/70 text-lg italic mb-6 border-l-4 pl-4"
             style={{ borderColor: `rgba(${rgbColor}, 0.5)` }}>
            &ldquo;{personality.tagline}&rdquo;
          </p>

          {/* MBTI Dimension Pills */}
          <div className="flex flex-wrap gap-2 mb-6">
            {Object.entries(dimensions).map(([key, value]) => (
              <span
                key={key}
                className="px-3 py-1.5 rounded-lg text-sm font-semibold border"
                style={{
                  color: personality.color,
                  borderColor: `rgba(${rgbColor}, 0.3)`,
                  background: `rgba(${rgbColor}, 0.1)`,
                }}
              >
                {value}
              </span>
            ))}
          </div>

          {/* Top 3 */}
          <div className="mb-6">
            <p className="text-xs text-white/40 uppercase tracking-wider mb-3 font-semibold">
              Top 3 Predicted Types
            </p>
            <div className="flex flex-wrap gap-3">
              {top_3.map((t) => (
                <div
                  key={t.rank}
                  className="flex items-center gap-2 px-3 py-2 rounded-lg border border-white/10"
                  style={{ background: `rgba(${hexToRgb(t.color)}, 0.08)` }}
                >
                  <span className="text-lg">{t.emoji}</span>
                  <div>
                    <div className="text-sm font-bold text-white">{t.mbti_type}</div>
                    <div className="text-xs text-white/50">{(t.probability * 100).toFixed(1)}%</div>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Action Buttons */}
          <div className="flex flex-wrap gap-2">
            <button
              onClick={handleCopy}
              className="btn-secondary flex items-center gap-2 text-sm py-2 px-4"
            >
              {copied ? <CheckCircle size={15} className="text-green-400" /> : <Copy size={15} />}
              {copied ? "Copied!" : "Copy Results"}
            </button>
            <button
              onClick={handleShare}
              className="btn-secondary flex items-center gap-2 text-sm py-2 px-4"
            >
              <Share2 size={15} />
              Share
            </button>
            {onExportPDF && (
              <button
                onClick={onExportPDF}
                className="btn-secondary flex items-center gap-2 text-sm py-2 px-4"
              >
                <Download size={15} />
                Export PDF
              </button>
            )}
          </div>
        </div>
      </div>

      {/* Tabs */}
      <div className="glass-card overflow-hidden">
        {/* Tab Bar */}
        <div className="flex overflow-x-auto border-b border-white/[0.06] scrollbar-hide">
          {tabs.map((tab) => {
            const Icon    = tab.icon;
            const isActive = activeTab === tab.id;
            return (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`flex items-center gap-2 px-5 py-4 text-sm font-medium whitespace-nowrap transition-all duration-200 relative flex-shrink-0 ${
                  isActive ? "text-white" : "text-white/40 hover:text-white/70"
                }`}
              >
                <Icon size={15} />
                {tab.label}
                {isActive && (
                  <motion.div
                    layoutId="tab-indicator"
                    className="absolute bottom-0 left-0 right-0 h-0.5"
                    style={{ background: personality.color }}
                    transition={{ type: "spring", stiffness: 300, damping: 30 }}
                  />
                )}
              </button>
            );
          })}
        </div>

        {/* Tab Content */}
        <AnimatePresence mode="wait">
          <motion.div
            key={activeTab}
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -10 }}
            transition={{ duration: 0.2 }}
            className="p-6 lg:p-8"
          >
            {activeTab === "overview" && (
              <div className="space-y-6">
                <p className="text-white/80 leading-relaxed text-base">{personality.description}</p>

                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                  {/* Strengths */}
                  <div>
                    <h3 className="flex items-center gap-2 text-sm font-bold text-white/80 mb-3 uppercase tracking-wider">
                      <Zap size={14} className="text-emerald-400" />
                      Strengths
                    </h3>
                    <ul className="space-y-2">
                      {personality.strengths.map((s, i) => (
                        <li key={i} className="flex items-start gap-2 text-sm text-white/70">
                          <div className="mt-1 w-1.5 h-1.5 rounded-full bg-emerald-400 flex-shrink-0" />
                          {s}
                        </li>
                      ))}
                    </ul>
                  </div>

                  {/* Weaknesses */}
                  <div>
                    <h3 className="flex items-center gap-2 text-sm font-bold text-white/80 mb-3 uppercase tracking-wider">
                      <AlertTriangle size={14} className="text-amber-400" />
                      Challenges
                    </h3>
                    <ul className="space-y-2">
                      {personality.weaknesses.map((w, i) => (
                        <li key={i} className="flex items-start gap-2 text-sm text-white/70">
                          <div className="mt-1 w-1.5 h-1.5 rounded-full bg-amber-400 flex-shrink-0" />
                          {w}
                        </li>
                      ))}
                    </ul>
                  </div>
                </div>

                {/* Famous People */}
                <div>
                  <h3 className="flex items-center gap-2 text-sm font-bold text-white/80 mb-3 uppercase tracking-wider">
                    <Users size={14} style={{ color: personality.color }} />
                    Famous People
                  </h3>
                  <div className="flex flex-wrap gap-2">
                    {personality.famous_people.map((person) => (
                      <span
                        key={person}
                        className="text-sm px-3 py-1.5 rounded-full border border-white/10 text-white/70"
                      >
                        {person}
                      </span>
                    ))}
                  </div>
                </div>
              </div>
            )}

            {activeTab === "career" && (
              <div className="space-y-6">
                <div>
                  <h3 className="text-base font-bold text-white mb-2">Learning Style</h3>
                  <p className="text-white/70 leading-relaxed">{personality.learning_style}</p>
                </div>
                <div>
                  <h3 className="text-base font-bold text-white mb-2">Leadership Style</h3>
                  <p className="text-white/70 leading-relaxed">{personality.leadership_style}</p>
                </div>
                <div>
                  <h3 className="text-sm font-bold text-white/80 mb-3 uppercase tracking-wider">Suitable Careers</h3>
                  <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2">
                    {personality.careers.map((career) => (
                      <div
                        key={career}
                        className="flex items-center gap-2 px-4 py-3 rounded-lg border border-white/10 text-sm text-white/80 hover:border-white/20 transition-colors"
                      >
                        <Briefcase size={13} style={{ color: personality.color }} />
                        {career}
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            )}

            {activeTab === "communication" && (
              <div className="space-y-6">
                <div>
                  <h3 className="text-base font-bold text-white mb-2">Communication Style</h3>
                  <p className="text-white/70 leading-relaxed">{personality.communication_style}</p>
                </div>
                <div
                  className="p-5 rounded-xl border"
                  style={{ background: `rgba(${rgbColor}, 0.05)`, borderColor: `rgba(${rgbColor}, 0.2)` }}
                >
                  <p className="text-sm text-white/60 italic">
                    Understanding your communication style can transform your relationships and effectiveness
                    at work. Remember that every style has its strengths.
                  </p>
                </div>
              </div>
            )}

            {activeTab === "books" && (
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                {personality.suggested_books.map((book) => (
                  <div
                    key={book.title}
                    className="flex items-start gap-3 p-4 rounded-xl border border-white/10 hover:border-white/20 transition-all duration-200"
                  >
                    <div
                      className="w-10 h-14 rounded-lg flex items-center justify-center flex-shrink-0 text-white"
                      style={{ background: `rgba(${rgbColor}, 0.2)` }}
                    >
                      <BookOpen size={18} style={{ color: personality.color }} />
                    </div>
                    <div>
                      <p className="text-sm font-bold text-white">{book.title}</p>
                      <p className="text-xs text-white/50 mt-0.5">by {book.author}</p>
                    </div>
                  </div>
                ))}
              </div>
            )}

            {activeTab === "growth" && (
              <div className="space-y-3">
                <p className="text-white/60 text-sm mb-4">
                  Personal growth suggestions tailored to the {predicted_type} personality type:
                </p>
                {personality.growth_suggestions.map((suggestion, i) => (
                  <motion.div
                    key={i}
                    initial={{ opacity: 0, x: -10 }}
                    animate={{ opacity: 1, x: 0 }}
                    transition={{ delay: i * 0.05 }}
                    className="flex items-start gap-3 p-4 rounded-xl border border-white/10"
                  >
                    <div
                      className="w-7 h-7 rounded-full flex items-center justify-center text-xs font-bold flex-shrink-0 mt-0.5 text-white"
                      style={{ background: `rgba(${rgbColor}, 0.3)` }}
                    >
                      {i + 1}
                    </div>
                    <p className="text-sm text-white/70">{suggestion}</p>
                  </motion.div>
                ))}
              </div>
            )}
          </motion.div>
        </AnimatePresence>
      </div>

      {/* Disclaimer */}
      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 0.8 }}
        className="mt-4 p-4 rounded-xl border border-amber-500/20 bg-amber-500/5 flex items-start gap-3"
      >
        <AlertTriangle size={16} className="text-amber-400 flex-shrink-0 mt-0.5" />
        <p className="text-xs text-amber-200/60">{result.disclaimer}</p>
      </motion.div>
    </motion.div>
  );
}
