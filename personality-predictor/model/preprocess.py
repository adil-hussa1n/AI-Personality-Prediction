"""
preprocess.py
==============
Text Preprocessing Pipeline for MBTI Personality Prediction.

CONCEPTS EXPLAINED:
-------------------
1. TOKENIZATION: Breaking raw text into individual words/tokens.
   e.g. "I love coding" → ["I", "love", "coding"]

2. STOPWORD REMOVAL: Remove common words that carry no semantic meaning.
   e.g. "the", "is", "at" → removed. Reduces noise in the data.

3. LEMMATIZATION: Reduce words to their dictionary base form.
   e.g. "running" → "run", "better" → "good"
   Better than stemming because it produces real words.

4. TF-IDF (Term Frequency-Inverse Document Frequency):
   A numerical statistic that reflects how important a word is to a
   document relative to the entire corpus. Words that appear often in
   one document but rarely across all documents get higher scores.
   Formula: TF-IDF(t, d) = TF(t,d) × log(N / DF(t))

5. SENTENCE EMBEDDINGS: Dense vector representations of text that
   capture semantic meaning. Computed by SentenceTransformers using a
   pre-trained transformer model (all-MiniLM-L6-v2).

USAGE:
    from model.preprocess import MBTIPreprocessor
    preprocessor = MBTIPreprocessor()
    clean = preprocessor.clean_text("I love exploring new theories!")
"""

import re
import logging
from typing import Optional

import nltk
import spacy
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

logger = logging.getLogger(__name__)

# ── Download NLTK resources on first run ─────────────────
def ensure_nltk_resources() -> None:
    """Download required NLTK datasets if not already present."""
    resources = [
        ("corpora/stopwords", "stopwords"),
        ("corpora/wordnet", "wordnet"),
        ("tokenizers/punkt", "punkt"),
        ("corpora/omw-1.4", "omw-1.4"),
    ]
    for path, name in resources:
        try:
            nltk.data.find(path)
        except LookupError:
            logger.info(f"Downloading NLTK resource: {name}")
            nltk.download(name, quiet=True)


class MBTIPreprocessor:
    """
    Complete text preprocessing pipeline for MBTI text data.
    
    Pipeline steps:
    1. URL removal
    2. Lowercasing
    3. Special character removal
    4. Tokenization (spaCy)
    5. Stopword removal (NLTK)
    6. Lemmatization (spaCy)
    7. Short token filtering
    """

    # MBTI type mentions should be removed to prevent data leakage
    # (e.g. an INTJ wouldn't just say "I am INTJ" in a prediction scenario)
    MBTI_TYPES = {
        "intj", "intp", "entj", "entp",
        "infj", "infp", "enfj", "enfp",
        "istj", "isfj", "estj", "esfj",
        "istp", "isfp", "estp", "esfp",
    }

    def __init__(self) -> None:
        ensure_nltk_resources()
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words("english"))
        
        # Load spaCy model for tokenization + lemmatization
        try:
            self.nlp = spacy.load("en_core_web_sm", disable=["parser", "ner"])
            logger.info("spaCy model loaded: en_core_web_sm")
        except OSError:
            logger.warning(
                "spaCy model 'en_core_web_sm' not found. "
                "Run: python -m spacy download en_core_web_sm"
            )
            self.nlp = None

    def remove_urls(self, text: str) -> str:
        """Remove HTTP/HTTPS URLs from text."""
        return re.sub(r"http\S+|www\.\S+", " ", text)

    def remove_mbti_mentions(self, text: str) -> str:
        """
        Remove explicit MBTI type mentions to prevent data leakage.
        Without this, the model would learn to predict from type mentions
        rather than from genuine language patterns — that's cheating!
        """
        pattern = r"\b(" + "|".join(self.MBTI_TYPES) + r")\b"
        return re.sub(pattern, " ", text, flags=re.IGNORECASE)

    def clean_text(self, text: str) -> str:
        """
        Full preprocessing pipeline.
        
        Args:
            text: Raw text (may contain URLs, special chars, MBTI mentions)
            
        Returns:
            Cleaned, lemmatized text string ready for vectorization
        """
        if not text or not isinstance(text, str):
            return ""

        # Step 1: Remove URLs
        text = self.remove_urls(text)

        # Step 2: Remove MBTI type mentions (prevent leakage)
        text = self.remove_mbti_mentions(text)

        # Step 3: Lowercase
        text = text.lower()

        # Step 4: Remove special characters (keep letters and spaces)
        text = re.sub(r"[^a-z\s]", " ", text)

        # Step 5: Collapse multiple whitespace
        text = re.sub(r"\s+", " ", text).strip()

        # Step 6: Tokenize, remove stopwords, lemmatize
        if self.nlp:
            doc = self.nlp(text)
            tokens = [
                token.lemma_
                for token in doc
                if (
                    not token.is_stop
                    and not token.is_punct
                    and len(token.text) > 2
                    and token.text not in self.MBTI_TYPES
                )
            ]
        else:
            # Fallback: simple whitespace tokenization + NLTK lemmatizer
            tokens = text.split()
            tokens = [
                self.lemmatizer.lemmatize(t)
                for t in tokens
                if t not in self.stop_words and len(t) > 2
            ]

        return " ".join(tokens)

    def process_posts(self, raw_posts: str, separator: str = "|||") -> str:
        """
        Process the pipe-separated posts from the MBTI dataset.
        
        The Kaggle MBTI dataset stores multiple posts per user separated
        by '|||'. We clean each post individually then join them.
        
        Args:
            raw_posts: Pipe-separated string of social media posts
            separator: Separator between posts (default '|||')
            
        Returns:
            Single cleaned text string combining all posts
        """
        if not raw_posts:
            return ""
        
        posts = raw_posts.split(separator)
        cleaned_posts = [self.clean_text(p.strip()) for p in posts if p.strip()]
        return " ".join(cleaned_posts)
