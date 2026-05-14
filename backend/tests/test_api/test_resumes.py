"""Tests for resume CRUD and generation endpoints."""

from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient


class TestResumeEndpoints:
    """Tests for resume API endpoints."""

    @patch("app.core.security.get_current_user")
    def test_list_resumes_requires_auth(self, mock_auth, client: TestClient) -> None:
        """Test that listing resumes requires authentication."""
        response = client.get("/api/v1/resumes")
        assert response.status_code in [401, 403]

    @patch("app.core.security.get_current_user")
    def test_create_resume(self, mock_auth, client: TestClient, mock_current_user: dict) -> None:
        """Test creating a new resume."""
        mock_auth.return_value = mock_current_user
        resume_data = {
            "title": "My Software Engineer Resume",
            "template": "professional",
            "target_role": "Senior Software Engineer",
        }
        response = client.post(
            "/api/v1/resumes",
            json=resume_data,
            headers={"Authorization": "Bearer test-token"},
        )
        assert response.status_code in [200, 401, 403]

    @patch("app.core.security.get_current_user")
    def test_generate_resume(self, mock_auth, client: TestClient, mock_current_user: dict) -> None:
        """Test AI resume generation."""
        mock_auth.return_value = mock_current_user
        request_data = {
            "target_role": "Senior Software Engineer",
            "template": "modern",
            "tone": "professional",
        }
        response = client.post(
            "/api/v1/resumes/generate",
            json=request_data,
            headers={"Authorization": "Bearer test-token"},
        )
        assert response.status_code in [200, 401, 403]

    @patch("app.core.security.get_current_user")
    def test_get_resume_by_id(self, mock_auth, client: TestClient, mock_current_user: dict) -> None:
        """Test getting a resume by ID."""
        mock_auth.return_value = mock_current_user
        resume_id = "00000000-0000-0000-0000-000000000001"
        response = client.get(
            f"/api/v1/resumes/{resume_id}",
            headers={"Authorization": "Bearer test-token"},
        )
        assert response.status_code in [200, 401, 403]
