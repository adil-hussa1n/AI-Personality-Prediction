"use client";

/**
 * HowItWorksClient.tsx
 * =====================
 * Explains the ML/NLP pipeline in an educational, visual way.
 */

import { motion } from "framer-motion";
import { 
  FileText, Filter, Hash, Cpu, BarChart3, Sparkles,
  ArrowDown, ChevronRight, Database, GitBranch
} from "lucide-react";

const fadeUp = { hidden: { opacity: 0, y: 20 }, visible: { opacity: 1, y: 0 } };

const PIPELINE_STEPS = [
  {
    step: "01",
    icon: FileText,
    title: "Text Input",
    description: "You provide raw text — journal entries, forum posts, essays, or any personal writing. The more text you provide, the better.",
    detail: "Minimum 50 characters. Up to 50,000 characters or a .txt file upload (max 5MB).",
    color: "#6C63FF",
    example: `"I love exploring new philosophical ideas and spending time in deep thought..."`,
  },
  {
    step: "02",
    icon: Filter,
    title: "NLP Preprocessing",
    description: "The text is cleaned using spaCy and NLTK: URLs removed, lowercased, tokenized, stopwords removed, and lemmatized.",
    detail: "Stopwords like 'the', 'is', 'at' are removed. Words are reduced to their base form (running → run).",
    color: "#a855f7",
    example: `"love explor new philosophi idea spend time deep thought"`,
  },
  {
    step: "03",
    icon: Hash,
    title: "TF-IDF Vectorization",
    description: "Text is converted to a numerical feature vector using TF-IDF (Term Frequency-Inverse Document Frequency).",
    detail: "TF-IDF weights words by how distinctive they are to the document vs. the full corpus. Vocabulary of 10,000 terms.",
    color: "#ec4899",
    example: `Vector: [0.0, 0.23, 0.0, 0.41, 0.0, 0.18, ...]  (10,000 dimensions)`,
  },
  {
    step: "04",
    icon: Cpu,
    title: "ML Classification",
    description: "The feature vector is passed to the trained machine learning model (Linear SVM or Logistic Regression).",
    detail: "5 models are trained and compared. The best-performing model by F1-macro score is saved and used for predictions.",
    color: "#f59e0b",
    example: `Model: LinearSVC → Scores for all 16 MBTI classes`,
  },
  {
    step: "05",
    icon: BarChart3,
    title: "Probability Calibration",
    description: "Raw decision scores are converted to probabilities using Softmax normalization across all 16 classes.",
    detail: "Softmax: σ(x_i) = e^x / Σe^x. Ensures all class probabilities sum to 1.0.",
    color: "#06b6d4",
    example: `INFJ: 34.2%, INTJ: 21.1%, INFP: 15.3%, ... (sums to 100%)`,
  },
  {
    step: "06",
    icon: Sparkles,
    title: "Knowledge Enrichment",
    description: "The predicted MBTI type is matched to our comprehensive knowledge base of personality insights.",
    detail: "Returns: description, strengths, weaknesses, careers, famous people, books, and growth suggestions.",
    color: "#10b981",
    example: `INFJ → "The Advocate" — descriptions, careers, books, growth tips...`,
  },
];

const MODELS = [
  {
    name: "Logistic Regression",
    description: "Linear model using softmax for multi-class probability. Fast, interpretable, great baseline.",
    pros: ["Very fast training", "Interpretable", "Good probability calibration"],
    use: "Baseline & comparison",
    color: "#6C63FF",
  },
  {
    name: "Linear SVM",
    description: "Finds optimal hyperplane to maximize margin between personality classes in TF-IDF space.",
    pros: ["Best for high-dim sparse text", "Excellent accuracy", "Memory efficient"],
    use: "Usually the winner",
    color: "#a855f7",
  },
  {
    name: "Random Forest",
    description: "Ensemble of 100 decision trees. Robust, provides feature importance natively.",
    pros: ["Feature importance", "Robust to noise", "No scaling needed"],
    use: "Comparison & interpretability",
    color: "#ec4899",
  },
  {
    name: "Naive Bayes",
    description: "Probabilistic model based on Bayes' theorem. Assumes feature independence.",
    pros: ["Fastest training", "Works well for text", "Simple"],
    use: "Speed benchmark",
    color: "#f59e0b",
  },
  {
    name: "XGBoost",
    description: "Gradient boosted trees. State-of-the-art for many classification tasks.",
    pros: ["Often most accurate", "Handles imbalance", "Feature importance"],
    use: "Highest accuracy",
    color: "#10b981",
  },
];

export default function HowItWorksClient() {
  return (
    <div className="relative pt-28 pb-20">
      <div className="fixed inset-0 bg-grid pointer-events-none opacity-40" />

      <div className="container-app relative z-10 space-y-20">
        {/* Hero */}
        <motion.div
          initial="hidden"
          animate="visible"
          variants={{ visible: { transition: { staggerChildren: 0.1 } } }}
          className="text-center space-y-4"
        >
          <motion.h1 variants={fadeUp} className="text-4xl lg:text-5xl font-black text-white">
            How It <span className="gradient-text">Works</span>
          </motion.h1>
          <motion.p variants={fadeUp} className="text-white/50 max-w-2xl mx-auto text-lg">
            A deep-dive into the NLP and Machine Learning pipeline that powers
            the personality prediction system.
          </motion.p>
        </motion.div>

        {/* Pipeline */}
        <div>
          <h2 className="text-2xl font-black text-white text-center mb-12">
            The <span className="gradient-text">ML Pipeline</span>
          </h2>
          <div className="space-y-4">
            {PIPELINE_STEPS.map((step, i) => {
              const Icon = step.icon;
              return (
                <motion.div
                  key={step.step}
                  initial={{ opacity: 0, x: -20 }}
                  whileInView={{ opacity: 1, x: 0 }}
                  viewport={{ once: true }}
                  transition={{ delay: i * 0.05 }}
                >
                  <div className="glass-card p-6 lg:p-8">
                    <div className="flex flex-col lg:flex-row gap-6">
                      {/* Step number + icon */}
                      <div className="flex items-center gap-4 lg:flex-col lg:items-center lg:w-24 flex-shrink-0">
                        <div
                          className="w-14 h-14 rounded-2xl flex items-center justify-center"
                          style={{ background: `${step.color}20` }}
                        >
                          <Icon size={24} style={{ color: step.color }} />
                        </div>
                        <div className="text-4xl font-black text-white/10 lg:text-center">
                          {step.step}
                        </div>
                      </div>

                      {/* Content */}
                      <div className="flex-1 space-y-3">
                        <h3 className="text-xl font-bold text-white">{step.title}</h3>
                        <p className="text-white/70">{step.description}</p>
                        <p className="text-sm text-white/40">{step.detail}</p>

                        {/* Example */}
                        <div
                          className="mt-3 p-3 rounded-lg text-sm font-mono text-white/60"
                          style={{ background: `${step.color}08`, borderLeft: `3px solid ${step.color}40` }}
                        >
                          {step.example}
                        </div>
                      </div>
                    </div>
                  </div>

                  {i < PIPELINE_STEPS.length - 1 && (
                    <div className="flex justify-center my-2">
                      <ArrowDown size={20} className="text-white/20" />
                    </div>
                  )}
                </motion.div>
              );
            })}
          </div>
        </div>

        {/* Models Compared */}
        <div>
          <h2 className="text-2xl font-black text-white text-center mb-4">
            5 Models <span className="gradient-text">Compared</span>
          </h2>
          <p className="text-white/50 text-center mb-10 max-w-xl mx-auto">
            All 5 models are trained, then the best performer (by F1-macro score) is
            automatically selected for production use.
          </p>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
            {MODELS.map((model, i) => (
              <motion.div
                key={model.name}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ delay: i * 0.07 }}
                className="glass-card p-6"
                style={{ borderColor: `${model.color}20` }}
              >
                <div className="flex items-start justify-between mb-3">
                  <h3 className="text-sm font-bold text-white">{model.name}</h3>
                  <span
                    className="text-xs px-2 py-0.5 rounded-full font-medium"
                    style={{ background: `${model.color}20`, color: model.color }}
                  >
                    {model.use}
                  </span>
                </div>
                <p className="text-xs text-white/50 mb-4 leading-relaxed">{model.description}</p>
                <ul className="space-y-1">
                  {model.pros.map((pro) => (
                    <li key={pro} className="flex items-center gap-2 text-xs text-white/60">
                      <ChevronRight size={11} style={{ color: model.color }} />
                      {pro}
                    </li>
                  ))}
                </ul>
              </motion.div>
            ))}
          </div>
        </div>

        {/* Architecture diagram */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="glass-card p-8"
        >
          <h2 className="text-2xl font-black text-white mb-6 text-center">
            System <span className="gradient-text">Architecture</span>
          </h2>
          <div className="flex flex-wrap justify-center items-center gap-3 text-sm">
            {[
              { label: "Next.js Frontend", color: "#6C63FF", icon: "🖥️" },
              { label: "→" , color: "#ffffff20" },
              { label: "FastAPI Backend", color: "#a855f7", icon: "⚡" },
              { label: "→", color: "#ffffff20" },
              { label: "spaCy NLP", color: "#ec4899", icon: "📝" },
              { label: "→", color: "#ffffff20" },
              { label: "TF-IDF + ML", color: "#f59e0b", icon: "🤖" },
              { label: "→", color: "#ffffff20" },
              { label: "MBTI Knowledge Base", color: "#10b981", icon: "🧠" },
            ].map((item, i) =>
              item.label === "→" ? (
                <span key={i} className="text-white/20 text-lg">→</span>
              ) : (
                <div
                  key={item.label}
                  className="px-4 py-2.5 rounded-xl border text-white font-medium flex items-center gap-2"
                  style={{ borderColor: `${item.color}30`, background: `${item.color}10` }}
                >
                  <span>{item.icon}</span>
                  {item.label}
                </div>
              )
            )}
          </div>
        </motion.div>

        {/* Disclaimer */}
        <div className="glass-card p-6 border-amber-500/20 bg-amber-500/5 text-center">
          <p className="text-amber-200/70 text-sm">
            ⚠️ <strong>Educational Disclaimer:</strong> This system predicts personality type based on
            language patterns. It is NOT a scientifically validated psychological assessment.
            MBTI itself has mixed scientific support. Use these results for self-reflection and
            entertainment, not clinical diagnosis.
          </p>
        </div>
      </div>
    </div>
  );
}
