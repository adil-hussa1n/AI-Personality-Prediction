/**
 * Footer.tsx
 * ===========
 * Site footer with links, disclaimer, and branding.
 */

import Link from "next/link";
import { Brain, GitBranch, ExternalLink } from "lucide-react";

export default function Footer() {
  return (
    <footer className="border-t border-white/[0.06] mt-20">
      <div className="container-app py-12">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-10">
          {/* Brand */}
          <div className="space-y-4">
            <div className="flex items-center gap-2.5">
              <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-[#6c63ff] to-[#ec4899] flex items-center justify-center">
                <Brain size={16} className="text-white" />
              </div>
              <span className="font-bold text-white">Personality <span className="gradient-text">AI</span></span>
            </div>
            <p className="text-sm text-white/50 leading-relaxed max-w-xs">
              AI-powered MBTI personality prediction using Natural Language Processing
              and Machine Learning. For educational purposes only.
            </p>
          </div>

          {/* Links */}
          <div>
            <h3 className="text-sm font-semibold text-white/80 mb-4 tracking-wider uppercase">Navigation</h3>
            <ul className="space-y-2">
              {[
                { href: "/",                 label: "Home"              },
                { href: "/predict",          label: "Predict"           },
                { href: "/how-it-works",     label: "How It Works"      },
                { href: "/model-performance",label: "Model Performance" },
                { href: "/about",            label: "About"             },
              ].map((link) => (
                <li key={link.href}>
                  <Link
                    href={link.href}
                    className="text-sm text-white/50 hover:text-white transition-colors duration-200"
                  >
                    {link.label}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          {/* Resources */}
          <div>
            <h3 className="text-sm font-semibold text-white/80 mb-4 tracking-wider uppercase">Tech Stack</h3>
            <ul className="space-y-2">
              {[
                { label: "Next.js 15",         href: "https://nextjs.org" },
                { label: "FastAPI",             href: "https://fastapi.tiangolo.com" },
                { label: "scikit-learn",        href: "https://scikit-learn.org" },
                { label: "spaCy NLP",           href: "https://spacy.io" },
                { label: "Framer Motion",       href: "https://www.framer.com/motion" },
              ].map((item) => (
                <li key={item.label}>
                  <a
                    href={item.href}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="text-sm text-white/50 hover:text-white transition-colors duration-200 flex items-center gap-1 group"
                  >
                    {item.label}
                    <ExternalLink size={11} className="opacity-0 group-hover:opacity-100 transition-opacity" />
                  </a>
                </li>
              ))}
            </ul>
          </div>
        </div>

        {/* Bottom Bar */}
        <div className="mt-10 pt-6 border-t border-white/[0.06] flex flex-col md:flex-row justify-between items-center gap-4">
          <p className="text-xs text-white/30">
            © {new Date().getFullYear()} AI Personality Predictor. Built with ❤️ using ML & NLP.
          </p>
          <div className="flex items-center gap-4">
            <a
              href="https://github.com"
              target="_blank"
              rel="noopener noreferrer"
              className="text-white/30 hover:text-white transition-colors duration-200"
              aria-label="GitHub"
            >
              <GitBranch size={18} />
            </a>
            <p className="text-xs text-white/30 max-w-sm text-right">
              ⚠️ Not a scientifically validated psychological assessment.
            </p>
          </div>
        </div>
      </div>
    </footer>
  );
}
