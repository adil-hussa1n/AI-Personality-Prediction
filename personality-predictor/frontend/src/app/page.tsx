"use client";

/**
 * Home Page (/)
 * ==============
 * Hero section with animated background, feature cards, MBTI type grid,
 * and call-to-action. The landing page that wows users on first visit.
 */

import { motion } from "framer-motion";
import Link from "next/link";
import {
  Brain, Zap, Shield, BarChart3, BookOpen, Users,
  ArrowRight, ChevronRight, Sparkles, Target
} from "lucide-react";

const fadeUp = {
  hidden:  { opacity: 0, y: 30 },
  visible: { opacity: 1, y: 0 },
};

const stagger = {
  visible: { transition: { staggerChildren: 0.1 } },
};

const MBTI_TYPES = [
  { type: "INTJ", name: "Architect",   emoji: "🏛️", color: "#6C63FF" },
  { type: "INTP", name: "Logician",    emoji: "🔬", color: "#00BCD4" },
  { type: "ENTJ", name: "Commander",   emoji: "⚡", color: "#FF5722" },
  { type: "ENTP", name: "Debater",     emoji: "💡", color: "#FF9800" },
  { type: "INFJ", name: "Advocate",    emoji: "🌿", color: "#9C27B0" },
  { type: "INFP", name: "Mediator",    emoji: "🌸", color: "#4CAF50" },
  { type: "ENFJ", name: "Protagonist", emoji: "🌟", color: "#E91E63" },
  { type: "ENFP", name: "Campaigner",  emoji: "🎨", color: "#FF4081" },
  { type: "ISTJ", name: "Logistician", emoji: "📋", color: "#607D8B" },
  { type: "ISFJ", name: "Defender",    emoji: "🛡️", color: "#8BC34A" },
  { type: "ESTJ", name: "Executive",   emoji: "⚖️", color: "#795548" },
  { type: "ESFJ", name: "Consul",      emoji: "🌻", color: "#F44336" },
  { type: "ISTP", name: "Virtuoso",    emoji: "🔧", color: "#009688" },
  { type: "ISFP", name: "Adventurer",  emoji: "🎵", color: "#00BFA5" },
  { type: "ESTP", name: "Entrepreneur",emoji: "🚀", color: "#FF6F00" },
  { type: "ESFP", name: "Entertainer", emoji: "🎭", color: "#FFCA28" },
];

const FEATURES = [
  {
    icon: Brain,
    title: "AI-Powered NLP",
    description: "Advanced Natural Language Processing analyzes your writing patterns, word choice, and communication style.",
    color: "#6C63FF",
  },
  {
    icon: Target,
    title: "MBTI Prediction",
    description: "Predicts your Myers-Briggs Type Indicator from text using machine learning trained on thousands of examples.",
    color: "#a855f7",
  },
  {
    icon: BarChart3,
    title: "Probability Scores",
    description: "See confidence levels and probability distributions across all 16 personality types, not just the top result.",
    color: "#ec4899",
  },
  {
    icon: BookOpen,
    title: "Rich Insights",
    description: "Get detailed profiles including strengths, careers, books, famous people, and personal growth suggestions.",
    color: "#06b6d4",
  },
  {
    icon: Zap,
    title: "Instant Results",
    description: "Predictions are generated in under a second. Paste text or upload a file and get your results immediately.",
    color: "#f59e0b",
  },
  {
    icon: Shield,
    title: "Private & Secure",
    description: "Your text is never stored. All processing happens in-memory and results are not saved on our servers.",
    color: "#10b981",
  },
];

const STATS = [
  { value: "16",    label: "Personality Types",    icon: Users    },
  { value: "5",     label: "ML Models Compared",   icon: Brain    },
  { value: "98%",   label: "TypeScript Coverage",  icon: Sparkles },
  { value: "<1s",   label: "Prediction Speed",     icon: Zap      },
];

export default function HomePage() {
  return (
    <div className="relative overflow-hidden">
      {/* Background decoration */}
      <div className="fixed inset-0 bg-grid pointer-events-none" />
      <div className="fixed top-0 left-1/2 -translate-x-1/2 w-[900px] h-[500px] rounded-full blur-[120px] opacity-10 pointer-events-none"
           style={{ background: "radial-gradient(ellipse, #6c63ff 0%, #a855f7 50%, #ec4899 100%)" }} />

      {/* ── HERO ─────────────────────────────────────────────── */}
      <section className="relative pt-36 pb-20 lg:pt-48 lg:pb-28">
        <div className="container-app text-center">
          <motion.div
            initial="hidden"
            animate="visible"
            variants={stagger}
            className="space-y-6 max-w-4xl mx-auto"
          >
            {/* Badge */}
            <motion.div variants={fadeUp} className="flex justify-center">
              <span className="inline-flex items-center gap-2 px-4 py-2 rounded-full border border-[#6c63ff]/30 bg-[#6c63ff]/10 text-[#6c63ff] text-sm font-semibold">
                <Sparkles size={14} />
                AI-Powered Personality Analysis
              </span>
            </motion.div>

            {/* Headline */}
            <motion.h1
              variants={fadeUp}
              className="text-5xl lg:text-7xl font-black leading-tight tracking-tight"
            >
              Discover Your{" "}
              <span className="gradient-text">Personality Type</span>
              <br />
              with AI
            </motion.h1>

            {/* Subtitle */}
            <motion.p
              variants={fadeUp}
              className="text-lg lg:text-xl text-white/60 max-w-2xl mx-auto leading-relaxed"
            >
              Paste your writing and let our machine learning model predict your MBTI
              personality type. Get instant insights into your strengths, career paths,
              and personal growth opportunities.
            </motion.p>

            {/* CTAs */}
            <motion.div
              variants={fadeUp}
              className="flex flex-col sm:flex-row gap-3 justify-center pt-2"
            >
              <Link
                href="/predict"
                className="btn-primary flex items-center justify-center gap-2 text-base py-4 px-8 glow-pulse"
              >
                <Zap size={18} />
                Predict My Personality
                <ArrowRight size={16} />
              </Link>
              <Link
                href="/how-it-works"
                className="btn-secondary flex items-center justify-center gap-2 text-base py-4 px-8"
              >
                How It Works
                <ChevronRight size={16} />
              </Link>
            </motion.div>

            {/* Disclaimer */}
            <motion.p variants={fadeUp} className="text-xs text-white/25">
              ⚠️ For educational purposes only — not a validated clinical assessment
            </motion.p>
          </motion.div>

          {/* Animated floating type cards */}
          <motion.div
            initial={{ opacity: 0, y: 60 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.6, duration: 0.8 }}
            className="mt-20 flex justify-center gap-3 flex-wrap"
          >
            {["INTJ", "ENFP", "INFJ", "ESTP", "INTP"].map((type, i) => {
              const data = MBTI_TYPES.find((m) => m.type === type)!;
              return (
                <motion.div
                  key={type}
                  animate={{ y: [0, -8, 0] }}
                  transition={{ duration: 3, delay: i * 0.4, repeat: Infinity, ease: "easeInOut" }}
                  className="flex items-center gap-2 px-4 py-2.5 rounded-xl glass-card border-white/10"
                >
                  <span className="text-xl">{data.emoji}</span>
                  <div>
                    <div className="text-sm font-bold text-white">{type}</div>
                    <div className="text-xs text-white/40">{data.name}</div>
                  </div>
                </motion.div>
              );
            })}
          </motion.div>
        </div>
      </section>

      {/* ── STATS ─────────────────────────────────────────────── */}
      <section className="py-12 border-y border-white/[0.06]">
        <div className="container-app">
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-6">
            {STATS.map((stat, i) => {
              const Icon = stat.icon;
              return (
                <motion.div
                  key={stat.label}
                  initial={{ opacity: 0, y: 20 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  viewport={{ once: true }}
                  transition={{ delay: i * 0.1 }}
                  className="text-center"
                >
                  <div className="text-3xl lg:text-4xl font-black gradient-text mb-1">
                    {stat.value}
                  </div>
                  <div className="text-sm text-white/40">{stat.label}</div>
                </motion.div>
              );
            })}
          </div>
        </div>
      </section>

      {/* ── FEATURES ─────────────────────────────────────────────── */}
      <section className="section">
        <div className="container-app">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="text-center mb-14"
          >
            <h2 className="text-3xl lg:text-4xl font-black text-white mb-4">
              Everything You Need to{" "}
              <span className="gradient-text">Know Yourself</span>
            </h2>
            <p className="text-white/50 max-w-xl mx-auto">
              Our system goes beyond a simple type prediction — we provide a comprehensive
              personality profile with actionable insights.
            </p>
          </motion.div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
            {FEATURES.map((feature, i) => {
              const Icon = feature.icon;
              return (
                <motion.div
                  key={feature.title}
                  initial={{ opacity: 0, y: 20 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  viewport={{ once: true }}
                  transition={{ delay: i * 0.1 }}
                  className="glass-card p-6 group"
                >
                  <div
                    className="w-12 h-12 rounded-xl flex items-center justify-center mb-4 transition-transform group-hover:scale-110 duration-300"
                    style={{ background: `${feature.color}20` }}
                  >
                    <Icon size={22} style={{ color: feature.color }} />
                  </div>
                  <h3 className="text-base font-bold text-white mb-2">{feature.title}</h3>
                  <p className="text-sm text-white/50 leading-relaxed">{feature.description}</p>
                </motion.div>
              );
            })}
          </div>
        </div>
      </section>

      {/* ── 16 TYPES GRID ─────────────────────────────────────────── */}
      <section className="section bg-[#12121a]/50">
        <div className="container-app">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="text-center mb-14"
          >
            <h2 className="text-3xl lg:text-4xl font-black text-white mb-4">
              All <span className="gradient-text">16 Personality Types</span>
            </h2>
            <p className="text-white/50 max-w-xl mx-auto">
              Which one are you? Our AI analyzes your writing to find your best match.
            </p>
          </motion.div>

          <div className="grid grid-cols-2 sm:grid-cols-4 lg:grid-cols-8 gap-3">
            {MBTI_TYPES.map((mbti, i) => (
              <motion.div
                key={mbti.type}
                initial={{ opacity: 0, scale: 0.8 }}
                whileInView={{ opacity: 1, scale: 1 }}
                viewport={{ once: true }}
                transition={{ delay: i * 0.03 }}
                whileHover={{ scale: 1.05, y: -4 }}
                className="glass-card p-4 text-center cursor-default"
                style={{ borderColor: `${mbti.color}20` }}
              >
                <div className="text-2xl mb-2">{mbti.emoji}</div>
                <div className="text-sm font-bold text-white">{mbti.type}</div>
                <div className="text-[10px] text-white/40 mt-0.5">{mbti.name}</div>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* ── CTA ─────────────────────────────────────────────────────── */}
      <section className="section">
        <div className="container-app">
          <motion.div
            initial={{ opacity: 0, scale: 0.95 }}
            whileInView={{ opacity: 1, scale: 1 }}
            viewport={{ once: true }}
            className="glass-card p-12 text-center relative overflow-hidden"
            style={{ borderColor: "rgba(108, 99, 255, 0.2)" }}
          >
            <div className="absolute inset-0 pointer-events-none opacity-20"
                 style={{ background: "radial-gradient(ellipse at center, #6c63ff 0%, transparent 70%)" }} />
            <div className="relative z-10 space-y-6">
              <div className="text-5xl mb-4">🧠</div>
              <h2 className="text-3xl lg:text-4xl font-black text-white">
                Ready to Discover{" "}
                <span className="gradient-text">Who You Are?</span>
              </h2>
              <p className="text-white/60 max-w-lg mx-auto">
                Paste any personal writing — journal entries, social media posts, or essays —
                and let AI reveal your personality type in seconds.
              </p>
              <Link
                href="/predict"
                className="btn-primary inline-flex items-center gap-2 text-base py-4 px-10"
              >
                <Zap size={18} />
                Get Started Free
                <ArrowRight size={16} />
              </Link>
            </div>
          </motion.div>
        </div>
      </section>
    </div>
  );
}
