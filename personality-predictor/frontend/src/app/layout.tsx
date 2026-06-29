/**
 * layout.tsx
 * ===========
 * Root layout for the Next.js App Router.
 * Wraps every page with: fonts, metadata, theme provider, navbar, footer.
 */

import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";
import Navbar from "@/components/Navbar";
import Footer from "@/components/Footer";

const inter = Inter({
  subsets: ["latin"],
  variable: "--font-inter",
  display: "swap",
});

export const metadata: Metadata = {
  title: {
    default: "AI Personality Predictor — Discover Your MBTI Type",
    template: "%s | AI Personality Predictor",
  },
  description:
    "Discover your MBTI personality type using AI and Natural Language Processing. " +
    "Paste text or upload a file to get your personality prediction with strengths, " +
    "careers, and personal growth insights. For educational purposes only.",
  keywords: [
    "MBTI", "personality test", "personality prediction", "AI personality",
    "Myers-Briggs", "NLP personality", "machine learning", "personality type",
    "INTJ", "INFP", "ENFP", "introvert", "extrovert",
  ],
  authors: [{ name: "AI Personality Predictor" }],
  openGraph: {
    title: "AI Personality Predictor",
    description: "Discover your MBTI personality type using AI",
    type: "website",
  },
  robots: {
    index: true,
    follow: true,
  },
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className={inter.variable} suppressHydrationWarning>
      <body className="min-h-screen bg-[#0a0a0f] text-white antialiased">
        <div className="relative flex min-h-screen flex-col">
          <Navbar />
          <main className="flex-1">{children}</main>
          <Footer />
        </div>
      </body>
    </html>
  );
}
