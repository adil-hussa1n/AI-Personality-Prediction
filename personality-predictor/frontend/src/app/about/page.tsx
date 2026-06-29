import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "About",
  description: "About the AI Personality Predictor — built with Next.js, FastAPI, scikit-learn, and spaCy.",
};

import AboutClient from "./AboutClient";

export default function AboutPage() {
  return <AboutClient />;
}
