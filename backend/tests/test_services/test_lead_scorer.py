"""Tests for lead scoring algorithm."""

import pytest

from app.services.lead_scorer import LeadScorer


class TestLeadScorer:
    """Tests for the lead scorer service."""

    @pytest.fixture
    def scorer(self) -> LeadScorer:
        """Create a LeadScorer instance."""
        return LeadScorer()

    @pytest.mark.asyncio
    async def test_score_lead_with_complete_data(
        self,
        scorer: LeadScorer,
        sample_lead: dict,
    ) -> None:
        """Test scoring a lead with complete data."""
        result = await scorer.score_lead(sample_lead)
        assert "score" in result
        assert "factors" in result
        assert result["score"] >= 0
        assert result["score"] <= 100

    @pytest.mark.asyncio
    async def test_score_lead_with_high_value_title(self, scorer: LeadScorer) -> None:
        """Test that high-value titles get higher scores."""
        lead = {
            "name": "John",
            "title": "VP Engineering",
            "company": "BigCorp",
            "email": "john@bigcorp.com",
            "linkedin_url": "https://linkedin.com/in/john",
            "is_verified": True,
        }
        result = await scorer.score_lead(lead)
        assert result["factors"]["title_relevance"] == 30

    @pytest.mark.asyncio
    async def test_score_lead_with_minimal_data(self, scorer: LeadScorer) -> None:
        """Test scoring with minimal data."""
        lead = {"name": "Unknown Person", "is_verified": False}
        result = await scorer.score_lead(lead)
        assert result["score"] < 30  # Low score for incomplete data

    @pytest.mark.asyncio
    async def test_batch_score(self, scorer: LeadScorer) -> None:
        """Test batch scoring multiple leads."""
        leads = [
            {"id": "1", "name": "Lead 1", "title": "CTO", "email": "a@b.com"},
            {"id": "2", "name": "Lead 2", "title": "Intern"},
        ]
        results = await scorer.batch_score(leads)
        assert len(results) == 2
        # CTO should score higher
        assert results[0]["score"] >= results[1]["score"]

    @pytest.mark.asyncio
    async def test_assess_relevance(self, scorer: LeadScorer) -> None:
        """Test relevance assessment against criteria."""
        lead = {
            "title": "Engineering Manager",
            "company": "Google",
        }
        criteria = {
            "titles": ["Engineering Manager", "VP Engineering"],
            "companies": ["Google", "Meta"],
        }
        score = await scorer.assess_relevance(lead, criteria)
        assert score == 60.0  # Title match (30) + Company match (30)

    def test_score_completeness(self, scorer: LeadScorer) -> None:
        """Test data completeness scoring."""
        complete_lead = {
            "email": "test@test.com",
            "linkedin_url": "https://linkedin.com/in/test",
            "company": "TestCo",
            "title": "CEO",
        }
        score = scorer._score_completeness(complete_lead)
        assert score == 25  # All fields present
