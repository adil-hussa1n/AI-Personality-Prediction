import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "How It Works",
  description:
    "Learn how the AI Personality Predictor works — from text preprocessing to machine learning prediction. Understand the NLP and ML pipeline.",
};

import HowItWorksClient from "./HowItWorksClient";

export default function HowItWorksPage() {
  return <HowItWorksClient />;
}
