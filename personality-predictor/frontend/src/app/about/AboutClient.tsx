"use client";

import { motion } from "framer-motion";
import Link from "next/link";
import { Brain, Code2, Database, Layers, ArrowRight, ExternalLink, AlertTriangle } from "lucide-react";

const fadeUp = { hidden: { opacity: 0, y: 20 }, visible: { opacity: 1, y: 0 } };

const TECH_STACK = [
  {
    category: "Frontend",
    icon: Layers,
    color: "#6C63FF",
    items: [
      { name: "Next.js 15",      desc: "React framework with App Router" },
      { name: "TypeScript",      desc: "Type-safe JavaScript" },
      { name: "Tailwind CSS",    desc: "Utility-first CSS framework" },
      { name: "Framer Motion",   desc: "Animation library" },
      { name: "Lucide React",    desc: "Icon library" },
      { name: "Plotly.js",       desc: "Interactive charts" },
    ],
  },
  {
    category: "Backend",
    icon: Code2,
    color: "#a855f7",
    items: [
      { name: "FastAPI",          desc: "Modern Python web framework" },
      { name: "Pydantic v2",      desc: "Data validation" },
      { name: "Uvicorn",          desc: "ASGI server" },
      { name: "Python 3.12",      desc: "Core language" },
    ],
  },
  {
    category: "Machine Learning",
    icon: Brain,
    color: "#ec4899",
    items: [
      { name: "scikit-learn",     desc: "ML algorithms and pipelines" },
      { name: "spaCy",            desc: "NLP tokenization & lemmatization" },
      { name: "NLTK",             desc: "Stopword removal" },
      { name: "Pandas / NumPy",   desc: "Data processing" },
      { name: "Joblib",           desc: "Model serialization" },
    ],
  },
  {
    category: "Infrastructure",
    icon: Database,
    color: "#10b981",
    items: [
      { name: "Vercel",           desc: "Frontend deployment" },
      { name: "Render",           desc: "Backend deployment" },
      { name: "Docker",           desc: "Containerization" },
      { name: "GitHub Actions",   desc: "CI/CD pipeline" },
    ],
  },
];

export default function AboutClient() {
  return (
    <div className="relative pt-28 pb-20">
      <div className="fixed inset-0 bg-grid pointer-events-none opacity-40" />

      <div className="container-app relative z-10 space-y-16">
        {/* Hero */}
        <motion.div
          initial="hidden"
          animate="visible"
          variants={{ visible: { transition: { staggerChildren: 0.1 } } }}
          className="text-center max-w-3xl mx-auto space-y-6"
        >
          <motion.div variants={fadeUp} className="text-6xl">🧠</motion.div>
          <motion.h1 variants={fadeUp} className="text-4xl lg:text-5xl font-black text-white">
            About <span className="gradient-text">This Project</span>
          </motion.h1>
          <motion.p variants={fadeUp} className="text-white/60 text-lg leading-relaxed">
            The AI Personality Predictor is a full-stack, production-quality machine learning
            application that demonstrates the intersection of Natural Language Processing,
            Machine Learning, and modern web development.
          </motion.p>
        </motion.div>

        {/* Mission */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="glass-card p-8 lg:p-12 text-center relative overflow-hidden"
          style={{ borderColor: "rgba(108, 99, 255, 0.2)" }}
        >
          <div className="absolute inset-0 opacity-5 pointer-events-none"
               style={{ background: "radial-gradient(ellipse at center, #6c63ff 0%, transparent 70%)" }} />
          <div className="relative z-10 space-y-4 max-w-2xl mx-auto">
            <h2 className="text-2xl font-black text-white">Project Mission</h2>
            <p className="text-white/70 leading-relaxed">
              To build a production-quality, educational AI system that demonstrates how NLP
              and machine learning can analyze language patterns to make personality inferences.
              This project serves as a learning platform for ML, FastAPI, and Next.js.
            </p>
          </div>
        </motion.div>

        {/* Tech Stack */}
        <div>
          <h2 className="text-3xl font-black text-white text-center mb-10">
            <span className="gradient-text">Tech Stack</span>
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {TECH_STACK.map((category, i) => {
              const Icon = category.icon;
              return (
                <motion.div
                  key={category.category}
                  initial={{ opacity: 0, y: 20 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  viewport={{ once: true }}
                  transition={{ delay: i * 0.1 }}
                  className="glass-card p-6"
                  style={{ borderColor: `${category.color}20` }}
                >
                  <div className="flex items-center gap-3 mb-5">
                    <div
                      className="w-10 h-10 rounded-xl flex items-center justify-center"
                      style={{ background: `${category.color}20` }}
                    >
                      <Icon size={20} style={{ color: category.color }} />
                    </div>
                    <h3 className="text-lg font-bold text-white">{category.category}</h3>
                  </div>
                  <div className="space-y-2">
                    {category.items.map((item) => (
                      <div key={item.name} className="flex items-center justify-between py-2 border-b border-white/[0.05] last:border-0">
                        <span className="text-sm font-semibold text-white">{item.name}</span>
                        <span className="text-xs text-white/40">{item.desc}</span>
                      </div>
                    ))}
                  </div>
                </motion.div>
              );
            })}
          </div>
        </div>

        {/* Important Disclaimer */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="glass-card p-8 border-amber-500/20 bg-amber-500/5"
        >
          <div className="flex items-start gap-4">
            <AlertTriangle size={24} className="text-amber-400 flex-shrink-0 mt-1" />
            <div className="space-y-3">
              <h3 className="text-lg font-bold text-amber-300">Important Disclaimer</h3>
              <div className="text-sm text-amber-200/70 space-y-2 leading-relaxed">
                <p>
                  This application is built for <strong>educational and entertainment purposes only</strong>.
                  It is NOT a scientifically validated psychological assessment.
                </p>
                <p>
                  The MBTI (Myers-Briggs Type Indicator) framework itself has mixed empirical support
                  in psychology literature. It should not be used for clinical diagnosis,
                  hiring decisions, or other high-stakes purposes.
                </p>
                <p>
                  The ML model predicts based on language patterns in training data. Accuracy
                  depends heavily on text quality and length. Different texts from the same person
                  may yield different results.
                </p>
                <p>
                  For genuine psychological insights, please consult a qualified mental health
                  professional or psychologist.
                </p>
              </div>
            </div>
          </div>
        </motion.div>

        {/* CTA */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="text-center space-y-4"
        >
          <h2 className="text-2xl font-black text-white">
            Ready to <span className="gradient-text">Try It?</span>
          </h2>
          <div className="flex flex-wrap justify-center gap-3">
            <Link href="/predict" className="btn-primary flex items-center gap-2 py-3 px-6">
              Predict My Personality <ArrowRight size={16} />
            </Link>
            <Link href="/how-it-works" className="btn-secondary flex items-center gap-2 py-3 px-6">
              Learn How It Works
            </Link>
          </div>
        </motion.div>
      </div>
    </div>
  );
}
