"""Test fixtures and configuration."""

from typing import AsyncGenerator, Generator
from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client() -> Generator[TestClient, None, None]:
    """Create a test client for the FastAPI app.

    Yields:
        TestClient instance.
    """
    with TestClient(app) as c:
        yield c


@pytest.fixture
def mock_current_user() -> dict:
    """Mock authenticated user.

    Returns:
        User payload dict.
    """
    return {
        "user_id": "test-user-id-123",
        "payload": {"sub": "test-user-id-123", "email": "test@example.com"},
    }


@pytest.fixture
def mock_ai_service() -> AsyncMock:
    """Mock AI service.

    Returns:
        Mocked AIService instance.
    """
    mock = AsyncMock()
    mock.generate_text.return_value = "Generated text response"
    mock.generate_embedding.return_value = [0.1] * 1536
    mock.chat_completion.return_value = "Chat response"
    return mock


@pytest.fixture
def mock_db_session() -> AsyncMock:
    """Mock database session.

    Returns:
        Mocked AsyncSession.
    """
    session = AsyncMock()
    session.commit = AsyncMock()
    session.rollback = AsyncMock()
    session.close = AsyncMock()
    return session


@pytest.fixture
def sample_job() -> dict:
    """Sample job data for testing.

    Returns:
        Job data dict.
    """
    return {
        "id": "00000000-0000-0000-0000-000000000001",
        "title": "Senior Software Engineer",
        "company": "TechCorp",
        "location": "San Francisco, CA",
        "description": "We are looking for an experienced engineer...",
        "salary_min": 150000,
        "salary_max": 200000,
        "job_type": "full-time",
        "remote_type": "hybrid",
        "experience_level": "senior",
        "skills_required": ["Python", "FastAPI", "PostgreSQL", "Redis"],
        "source": "linkedin",
        "is_active": True,
    }


@pytest.fixture
def sample_user_profile() -> dict:
    """Sample user profile for testing.

    Returns:
        User profile data dict.
    """
    return {
        "skills": ["Python", "FastAPI", "React", "PostgreSQL"],
        "experience_years": 5,
        "target_roles": ["Senior Software Engineer", "Staff Engineer"],
        "target_industries": ["Technology", "SaaS"],
        "remote_preference": "hybrid",
        "salary_expectation_min": 140000,
        "salary_expectation_max": 200000,
    }


@pytest.fixture
def sample_lead() -> dict:
    """Sample lead data for testing.

    Returns:
        Lead data dict.
    """
    return {
        "id": "00000000-0000-0000-0000-000000000002",
        "name": "Jane Smith",
        "email": "jane@techcorp.com",
        "title": "VP of Engineering",
        "company": "TechCorp",
        "linkedin_url": "https://linkedin.com/in/janesmith",
        "is_verified": True,
        "status": "new",
    }
