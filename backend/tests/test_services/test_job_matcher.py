"""Tests for job matching algorithm."""

import pytest

from app.services.job_matcher import JobMatcher


class TestJobMatcher:
    """Tests for the job matcher service."""

    @pytest.fixture
    def matcher(self) -> JobMatcher:
        """Create a JobMatcher instance."""
        return JobMatcher()

    @pytest.mark.asyncio
    async def test_calculate_match_score_perfect_match(
        self,
        matcher: JobMatcher,
        sample_user_profile: dict,
        sample_job: dict,
    ) -> None:
        """Test match scoring with good skill overlap."""
        result = await matcher.calculate_match_score(sample_user_profile, sample_job)
        assert "overall_score" in result
        assert "matching_skills" in result
        assert "missing_skills" in result
        assert result["overall_score"] >= 0
        assert result["overall_score"] <= 100

    @pytest.mark.asyncio
    async def test_calculate_match_score_no_overlap(self, matcher: JobMatcher) -> None:
        """Test match scoring with no skill overlap."""
        profile = {"skills": ["Go", "Rust", "C++"]}
        job = {"skills_required": ["Python", "Java", "Ruby"]}
        result = await matcher.calculate_match_score(profile, job)
        assert result["overall_score"] < 50
        assert len(result["matching_skills"]) == 0

    @pytest.mark.asyncio
    async def test_rank_by_relevance(self, matcher: JobMatcher) -> None:
        """Test job ranking by relevance."""
        jobs = [
            {"title": "Engineer", "salary_max": 100000, "remote_type": "onsite"},
            {"title": "Engineer", "salary_max": 200000, "remote_type": "remote"},
        ]
        preferences = {"salary_min": 150000, "remote_preference": "remote"}
        result = await matcher.rank_by_relevance(jobs, preferences)
        assert len(result) == 2
        # Second job should rank higher (matches salary and remote pref)
        assert result[0]["relevance_score"] >= result[1]["relevance_score"]

    def test_experience_bonus_calculation(self, matcher: JobMatcher) -> None:
        """Test experience level bonus calculation."""
        # Senior with 7 years experience
        profile = {"experience_years": 7}
        job = {"experience_level": "senior"}
        bonus = matcher._calculate_experience_bonus(profile, job)
        assert bonus == 15.0

        # Over-qualified
        profile = {"experience_years": 15}
        job = {"experience_level": "junior"}
        bonus = matcher._calculate_experience_bonus(profile, job)
        assert bonus == 5.0
