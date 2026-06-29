"""
test_preprocess.py
===================
Unit tests for the text preprocessing pipeline.

RUN:
    pytest tests/model/test_preprocess.py -v
"""

import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

import pytest


class TestMBTIPreprocessorBasic:
    """Basic tests that don't require spaCy to be installed."""

    def test_remove_urls(self):
        """URLs should be stripped from text."""
        text = "Check out https://example.com and http://test.org for more info"
        import re
        cleaned = re.sub(r"http\S+|www\.\S+", " ", text)
        assert "https://example.com" not in cleaned
        assert "http://test.org" not in cleaned

    def test_remove_mbti_mentions(self):
        """MBTI type mentions should be removed to prevent data leakage."""
        import re
        mbti_types = r"\b(intj|intp|entj|entp|infj|infp|enfj|enfp|istj|isfj|estj|esfj|istp|isfp|estp|esfp)\b"
        text = "As an INTJ, I prefer working alone. Some people say INFP types are sensitive."
        cleaned = re.sub(mbti_types, " ", text, flags=re.IGNORECASE)
        assert "INTJ" not in cleaned
        assert "INFP" not in cleaned

    def test_lowercase(self):
        """Text should be converted to lowercase."""
        text = "Hello World THIS IS A TEST"
        assert text.lower() == "hello world this is a test"

    def test_special_char_removal(self):
        """Special characters should be removed."""
        import re
        text = "Hello, world! This is a test... (with punctuation)"
        cleaned = re.sub(r"[^a-z\s]", " ", text.lower())
        assert "!" not in cleaned
        assert "." not in cleaned
        assert "(" not in cleaned

    def test_whitespace_normalization(self):
        """Multiple spaces should be collapsed."""
        import re
        text = "hello    world   this     is"
        cleaned = re.sub(r"\s+", " ", text).strip()
        assert "  " not in cleaned


class TestDatasetGeneration:
    """Test the synthetic dataset generator."""

    def test_dataset_can_be_generated(self, tmp_path):
        """Dataset generator should create a valid CSV file."""
        import sys
        sys.path.insert(0, str(Path(__file__).parent.parent.parent))
        
        from data.generate_dataset import generate_dataset, MBTI_TYPES, OUTPUT_PATH
        import csv

        # Override output path for testing
        import data.generate_dataset as gen_module
        original_path = gen_module.OUTPUT_PATH
        gen_module.OUTPUT_PATH = tmp_path / "test_dataset.csv"
        gen_module.SAMPLES_PER_TYPE = 5  # Small for speed

        try:
            generate_dataset(samples_per_type=5)
            
            # Check file exists
            assert gen_module.OUTPUT_PATH.exists()

            # Check CSV structure
            with open(gen_module.OUTPUT_PATH) as f:
                reader = csv.DictReader(f)
                rows = list(reader)
            
            assert len(rows) == len(MBTI_TYPES) * 5
            assert "type" in rows[0]
            assert "posts" in rows[0]
            
            # Check all types are present
            types_in_data = {row["type"] for row in rows}
            for mbti in MBTI_TYPES:
                assert mbti in types_in_data

        finally:
            gen_module.OUTPUT_PATH = original_path
            gen_module.SAMPLES_PER_TYPE = 150

    def test_generated_posts_not_empty(self):
        """Each generated post should have content."""
        from data.generate_dataset import generate_post, MBTI_TYPES
        
        for mbti_type in MBTI_TYPES[:4]:  # Test first 4
            post = generate_post(mbti_type)
            assert post
            assert len(post) > 10

    def test_all_types_have_data(self):
        """All 16 MBTI types should have type-specific patterns."""
        from data.generate_dataset import TYPE_PATTERNS, MBTI_TYPES
        
        for mbti_type in MBTI_TYPES:
            assert mbti_type in TYPE_PATTERNS
            assert "words" in TYPE_PATTERNS[mbti_type]
            assert "phrases" in TYPE_PATTERNS[mbti_type]
            assert len(TYPE_PATTERNS[mbti_type]["words"]) >= 5
            assert len(TYPE_PATTERNS[mbti_type]["phrases"]) >= 4


class TestPersonalityData:
    """Test the personality knowledge base."""

    def test_all_16_types_present(self):
        """All 16 MBTI types should be in the knowledge base."""
        from model.personality_data import PERSONALITY_DATA, get_all_types
        
        expected_types = {
            "INTJ", "INTP", "ENTJ", "ENTP",
            "INFJ", "INFP", "ENFJ", "ENFP",
            "ISTJ", "ISFJ", "ESTJ", "ESFJ",
            "ISTP", "ISFP", "ESTP", "ESFP",
        }
        assert set(get_all_types()) == expected_types

    def test_each_type_has_required_fields(self):
        """Every personality type entry should have all required fields."""
        from model.personality_data import PERSONALITY_DATA
        
        required_fields = [
            "name", "tagline", "description", "strengths", "weaknesses",
            "careers", "communication_style", "learning_style", "leadership_style",
            "famous_people", "suggested_books", "growth_suggestions", "color", "emoji"
        ]
        
        for mbti_type, data in PERSONALITY_DATA.items():
            for field in required_fields:
                assert field in data, f"Missing field '{field}' in {mbti_type}"

    def test_strengths_and_weaknesses_are_lists(self):
        """Strengths and weaknesses should be non-empty lists."""
        from model.personality_data import PERSONALITY_DATA
        
        for mbti_type, data in PERSONALITY_DATA.items():
            assert isinstance(data["strengths"], list), f"{mbti_type}: strengths not a list"
            assert len(data["strengths"]) > 0, f"{mbti_type}: strengths is empty"
            assert isinstance(data["weaknesses"], list), f"{mbti_type}: weaknesses not a list"
            assert len(data["weaknesses"]) > 0, f"{mbti_type}: weaknesses is empty"

    def test_get_personality_function(self):
        """get_personality() should return the correct data."""
        from model.personality_data import get_personality
        
        data = get_personality("INTJ")
        assert data["name"] == "The Architect"
        assert data["emoji"] == "🏛️"

    def test_get_personality_raises_for_invalid_type(self):
        """get_personality() should raise KeyError for unknown types."""
        from model.personality_data import get_personality
        
        with pytest.raises(KeyError):
            get_personality("XXXX")

    def test_books_have_title_and_author(self):
        """All book recommendations should have title and author."""
        from model.personality_data import PERSONALITY_DATA
        
        for mbti_type, data in PERSONALITY_DATA.items():
            for book in data["suggested_books"]:
                assert "title" in book, f"{mbti_type}: book missing title"
                assert "author" in book, f"{mbti_type}: book missing author"
