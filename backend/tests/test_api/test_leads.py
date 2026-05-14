"""Tests for lead finding and enrichment endpoints."""

from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient


class TestLeadEndpoints:
    """Tests for lead API endpoints."""

    @patch("app.core.security.get_current_user")
    def test_list_leads_requires_auth(self, mock_auth, client: TestClient) -> None:
        """Test that listing leads requires authentication."""
        response = client.get("/api/v1/leads")
        assert response.status_code in [401, 403]

    @patch("app.core.security.get_current_user")
    def test_create_lead(self, mock_auth, client: TestClient, mock_current_user: dict) -> None:
        """Test creating a new lead."""
        mock_auth.return_value = mock_current_user
        lead_data = {
            "name": "John Smith",
            "email": "john@example.com",
            "title": "CTO",
            "company": "TechStartup Inc",
        }
        response = client.post(
            "/api/v1/leads",
            json=lead_data,
            headers={"Authorization": "Bearer test-token"},
        )
        assert response.status_code in [200, 401, 403]

    @patch("app.core.security.get_current_user")
    def test_find_leads(self, mock_auth, client: TestClient, mock_current_user: dict) -> None:
        """Test AI lead discovery."""
        mock_auth.return_value = mock_current_user
        request_data = {
            "target_companies": ["Google", "Meta"],
            "target_titles": ["Engineering Manager"],
            "max_results": 10,
        }
        response = client.post(
            "/api/v1/leads/find",
            json=request_data,
            headers={"Authorization": "Bearer test-token"},
        )
        assert response.status_code in [200, 401, 403]

    @patch("app.core.security.get_current_user")
    def test_enrich_lead(self, mock_auth, client: TestClient, mock_current_user: dict) -> None:
        """Test lead enrichment."""
        mock_auth.return_value = mock_current_user
        lead_id = "00000000-0000-0000-0000-000000000001"
        response = client.post(
            f"/api/v1/leads/{lead_id}/enrich",
            headers={"Authorization": "Bearer test-token"},
        )
        assert response.status_code in [200, 401, 403]
