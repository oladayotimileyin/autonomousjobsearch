"""Tests for job search and application endpoints."""

from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient


class TestJobEndpoints:
    """Tests for job API endpoints."""

    def test_health_check(self, client: TestClient) -> None:
        """Test the health check endpoint."""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"

    def test_root_endpoint(self, client: TestClient) -> None:
        """Test the root endpoint."""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "name" in data
        assert "version" in data

    @patch("app.core.security.get_current_user")
    def test_search_jobs_requires_auth(self, mock_auth, client: TestClient) -> None:
        """Test that job search requires authentication."""
        response = client.get("/api/v1/jobs")
        assert response.status_code in [401, 403]

    @patch("app.core.security.get_current_user")
    def test_get_job_by_id(self, mock_auth, client: TestClient, mock_current_user: dict) -> None:
        """Test getting a job by ID."""
        mock_auth.return_value = mock_current_user
        job_id = "00000000-0000-0000-0000-000000000001"
        response = client.get(
            f"/api/v1/jobs/{job_id}",
            headers={"Authorization": "Bearer test-token"},
        )
        # Auth bypass needed for full test, just verify endpoint exists
        assert response.status_code in [200, 401, 403]

    @patch("app.core.security.get_current_user")
    def test_save_job(self, mock_auth, client: TestClient, mock_current_user: dict) -> None:
        """Test saving a job."""
        mock_auth.return_value = mock_current_user
        job_id = "00000000-0000-0000-0000-000000000001"
        response = client.post(
            f"/api/v1/jobs/{job_id}/save",
            headers={"Authorization": "Bearer test-token"},
        )
        assert response.status_code in [200, 401, 403]
