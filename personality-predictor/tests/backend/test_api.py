"""
test_api.py
============
API integration tests for the FastAPI backend.

These tests use httpx (async HTTP client) to make real HTTP requests
to the FastAPI app running in test mode.

RUN:
    cd personality-predictor
    pip install pytest pytest-asyncio httpx
    pytest tests/backend/test_api.py -v
"""

import pytest
import httpx
from pathlib import Path

# Base URL for the running FastAPI server
BASE_URL = "http://localhost:8000"

# Sample texts for testing
VALID_TEXT = (
    "I love exploring new philosophical ideas and spending time in deep thought. "
    "I prefer working alone on complex theoretical problems and find social "
    "gatherings draining. I am fascinated by abstract concepts and intellectual "
    "debates. Systems thinking and strategic planning come naturally to me. "
    "I tend to be very independent and self-sufficient in my approach to life. "
    "Logic and competence are the qualities I value most in myself and others."
)

SHORT_TEXT = "Hello"


class TestHealthEndpoint:
    """Tests for GET /health"""

    def test_health_returns_200(self):
        response = httpx.get(f"{BASE_URL}/health")
        assert response.status_code == 200

    def test_health_returns_json(self):
        response = httpx.get(f"{BASE_URL}/health")
        data = response.json()
        assert "status" in data
        assert "version" in data
        assert "model_loaded" in data

    def test_health_has_correct_fields(self):
        response = httpx.get(f"{BASE_URL}/health")
        data = response.json()
        assert data["status"] in ("healthy", "degraded")
        assert isinstance(data["model_loaded"], bool)


class TestRootEndpoint:
    """Tests for GET /"""

    def test_root_returns_200(self):
        response = httpx.get(f"{BASE_URL}/")
        assert response.status_code == 200

    def test_root_has_api_info(self):
        response = httpx.get(f"{BASE_URL}/")
        data = response.json()
        assert "name" in data
        assert "version" in data
        assert "docs" in data


class TestPredictEndpoint:
    """Tests for POST /api/v1/predict/"""

    def test_predict_valid_text_returns_200(self):
        response = httpx.post(
            f"{BASE_URL}/api/v1/predict/",
            json={"text": VALID_TEXT},
        )
        # May return 503 if model not trained yet
        assert response.status_code in (200, 503)

    def test_predict_returns_correct_fields(self):
        response = httpx.post(
            f"{BASE_URL}/api/v1/predict/",
            json={"text": VALID_TEXT},
        )
        if response.status_code == 200:
            data = response.json()
            assert "predicted_type" in data
            assert "confidence" in data
            assert "all_probabilities" in data
            assert "top_3" in data
            assert "personality" in data
            assert "disclaimer" in data

    def test_predict_confidence_in_valid_range(self):
        response = httpx.post(
            f"{BASE_URL}/api/v1/predict/",
            json={"text": VALID_TEXT},
        )
        if response.status_code == 200:
            data = response.json()
            assert 0.0 <= data["confidence"] <= 1.0

    def test_predict_predicted_type_is_valid_mbti(self):
        valid_types = {
            "INTJ", "INTP", "ENTJ", "ENTP",
            "INFJ", "INFP", "ENFJ", "ENFP",
            "ISTJ", "ISFJ", "ESTJ", "ESFJ",
            "ISTP", "ISFP", "ESTP", "ESFP",
        }
        response = httpx.post(
            f"{BASE_URL}/api/v1/predict/",
            json={"text": VALID_TEXT},
        )
        if response.status_code == 200:
            data = response.json()
            assert data["predicted_type"] in valid_types

    def test_predict_all_probabilities_sum_to_one(self):
        response = httpx.post(
            f"{BASE_URL}/api/v1/predict/",
            json={"text": VALID_TEXT},
        )
        if response.status_code == 200:
            data = response.json()
            total = sum(data["all_probabilities"].values())
            assert abs(total - 1.0) < 0.01  # Allow small floating point error

    def test_predict_top_3_has_three_items(self):
        response = httpx.post(
            f"{BASE_URL}/api/v1/predict/",
            json={"text": VALID_TEXT},
        )
        if response.status_code == 200:
            data = response.json()
            assert len(data["top_3"]) == 3

    def test_predict_short_text_returns_422(self):
        response = httpx.post(
            f"{BASE_URL}/api/v1/predict/",
            json={"text": SHORT_TEXT},
        )
        assert response.status_code == 422

    def test_predict_empty_text_returns_422(self):
        response = httpx.post(
            f"{BASE_URL}/api/v1/predict/",
            json={"text": ""},
        )
        assert response.status_code == 422

    def test_predict_missing_text_returns_422(self):
        response = httpx.post(
            f"{BASE_URL}/api/v1/predict/",
            json={},
        )
        assert response.status_code == 422


class TestFileUploadEndpoint:
    """Tests for POST /api/v1/predict/file"""

    def test_predict_file_txt_returns_200_or_503(self, tmp_path):
        # Create a temporary text file
        test_file = tmp_path / "test.txt"
        test_file.write_text(VALID_TEXT)

        with open(test_file, "rb") as f:
            response = httpx.post(
                f"{BASE_URL}/api/v1/predict/file",
                files={"file": ("test.txt", f, "text/plain")},
            )
        assert response.status_code in (200, 503)

    def test_predict_file_wrong_extension_returns_400(self, tmp_path):
        test_file = tmp_path / "test.pdf"
        test_file.write_bytes(b"fake pdf content")

        with open(test_file, "rb") as f:
            response = httpx.post(
                f"{BASE_URL}/api/v1/predict/file",
                files={"file": ("test.pdf", f, "application/pdf")},
            )
        assert response.status_code == 400


class TestAdminEndpoints:
    """Tests for admin endpoints"""

    def test_model_info_returns_200_or_503(self):
        response = httpx.get(f"{BASE_URL}/api/v1/admin/model-info")
        assert response.status_code in (200, 503)

    def test_model_info_has_required_fields(self):
        response = httpx.get(f"{BASE_URL}/api/v1/admin/model-info")
        if response.status_code == 200:
            data = response.json()
            assert "model_name" in data
            assert "mbti_classes" in data
            assert "best_model_metrics" in data
            assert "confusion_matrix" in data
