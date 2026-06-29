"use client";

/**
 * Navbar.tsx
 * ===========
 * Responsive navigation bar with:
 * - Logo with gradient
 * - Navigation links with active states
 * - Mobile hamburger menu
 * - Glassmorphism backdrop blur
 */

import { useState, useEffect } from "react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { motion, AnimatePresence } from "framer-motion";
import { Brain, Menu, X, Zap } from "lucide-react";

const navLinks = [
  { href: "/",                label: "Home"            },
  { href: "/predict",         label: "Predict"         },
  { href: "/how-it-works",    label: "How It Works"    },
  { href: "/model-performance", label: "Performance"  },
  { href: "/about",           label: "About"           },
];

export default function Navbar() {
  const pathname  = usePathname();
  const [isOpen,     setIsOpen]     = useState(false);
  const [scrolled,   setScrolled]   = useState(false);

  // Add shadow on scroll
  useEffect(() => {
    const handler = () => setScrolled(window.scrollY > 20);
    window.addEventListener("scroll", handler, { passive: true });
    return () => window.removeEventListener("scroll", handler);
  }, []);

  // Close mobile menu on route change
  useEffect(() => { setIsOpen(false); }, [pathname]);

  return (
    <header
      className={`fixed top-0 left-0 right-0 z-50 transition-all duration-300 ${
        scrolled
          ? "backdrop-blur-xl bg-[#0a0a0f]/90 border-b border-white/[0.06] shadow-2xl"
          : "bg-transparent"
      }`}
    >
      <div className="container-app">
        <nav className="flex items-center justify-between h-16 lg:h-20">
          {/* Logo */}
          <Link href="/" className="flex items-center gap-2.5 group">
            <div className="relative">
              <div className="w-9 h-9 rounded-xl bg-gradient-to-br from-[#6c63ff] to-[#ec4899] flex items-center justify-center shadow-lg group-hover:scale-110 transition-transform duration-300">
                <Brain size={20} className="text-white" />
              </div>
              <div className="absolute -top-1 -right-1 w-3 h-3 rounded-full bg-[#6c63ff] opacity-0 group-hover:opacity-100 transition-opacity duration-300 animate-ping" />
            </div>
            <div>
              <span className="text-base font-bold text-white leading-none">
                Personality
              </span>
              <span className="gradient-text text-base font-bold leading-none ml-1">
                AI
              </span>
              <div className="text-[10px] text-white/40 font-medium tracking-widest uppercase leading-none mt-0.5">
                MBTI Predictor
              </div>
            </div>
          </Link>

          {/* Desktop Nav */}
          <div className="hidden lg:flex items-center gap-1">
            {navLinks.map((link) => {
              const isActive = pathname === link.href;
              return (
                <Link
                  key={link.href}
                  href={link.href}
                  className={`relative px-4 py-2 rounded-lg text-sm font-medium transition-all duration-200 ${
                    isActive
                      ? "text-white"
                      : "text-white/60 hover:text-white hover:bg-white/5"
                  }`}
                >
                  {isActive && (
                    <motion.span
                      layoutId="navbar-active"
                      className="absolute inset-0 rounded-lg bg-gradient-to-r from-[#6c63ff]/20 to-[#ec4899]/20 border border-white/10"
                      transition={{ type: "spring", bounce: 0.2, duration: 0.5 }}
                    />
                  )}
                  <span className="relative z-10">{link.label}</span>
                </Link>
              );
            })}
          </div>

          {/* CTA Button */}
          <div className="hidden lg:flex items-center gap-3">
            <Link
              href="/predict"
              className="btn-primary flex items-center gap-2 text-sm py-2.5 px-5"
            >
              <Zap size={15} />
              Try It Now
            </Link>
          </div>

          {/* Mobile Menu Toggle */}
          <button
            onClick={() => setIsOpen(!isOpen)}
            className="lg:hidden w-10 h-10 rounded-lg border border-white/10 flex items-center justify-center text-white/70 hover:text-white hover:bg-white/5 transition-all duration-200"
            aria-label="Toggle menu"
          >
            {isOpen ? <X size={20} /> : <Menu size={20} />}
          </button>
        </nav>
      </div>

      {/* Mobile Menu */}
      <AnimatePresence>
        {isOpen && (
          <motion.div
            initial={{ opacity: 0, height: 0 }}
            animate={{ opacity: 1, height: "auto" }}
            exit={{ opacity: 0, height: 0 }}
            transition={{ duration: 0.25, ease: "easeInOut" }}
            className="lg:hidden overflow-hidden border-t border-white/[0.06] backdrop-blur-xl bg-[#0a0a0f]/95"
          >
            <div className="container-app py-4 flex flex-col gap-1">
              {navLinks.map((link) => {
                const isActive = pathname === link.href;
                return (
                  <Link
                    key={link.href}
                    href={link.href}
                    className={`px-4 py-3 rounded-lg text-sm font-medium transition-all duration-200 ${
                      isActive
                        ? "bg-gradient-to-r from-[#6c63ff]/20 to-[#ec4899]/20 text-white border border-white/10"
                        : "text-white/60 hover:text-white hover:bg-white/5"
                    }`}
                  >
                    {link.label}
                  </Link>
                );
              })}
              <Link
                href="/predict"
                className="btn-primary flex items-center justify-center gap-2 text-sm mt-2"
              >
                <Zap size={15} />
                Try It Now
              </Link>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </header>
  );
}
