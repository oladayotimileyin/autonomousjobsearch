"""Job matching service using AI and semantic search."""

import logging
from typing import Any, Dict, List, Optional

from app.services.ai_service import AIService

logger = logging.getLogger(__name__)


class JobMatcher:
    """Matches jobs to user profiles using AI-powered semantic analysis."""

    def __init__(self) -> None:
        """Initialize the job matcher."""
        self.ai_service = AIService()

    async def match_jobs_to_profile(
        self,
        user_profile: Dict[str, Any],
        jobs: List[Dict[str, Any]],
        top_k: int = 20,
    ) -> List[Dict[str, Any]]:
        """Match jobs to a user profile and rank by relevance.

        Args:
            user_profile: User profile data including skills and preferences.
            jobs: List of job data to match against.
            top_k: Number of top matches to return.

        Returns:
            List of jobs with match scores, sorted by relevance.
        """
        matched_jobs = []
        for job in jobs:
            score = await self.calculate_match_score(user_profile, job)
            matched_jobs.append({
                "job": job,
                "match_score": score["overall_score"],
                "matching_skills": score["matching_skills"],
                "missing_skills": score["missing_skills"],
                "reasoning": score["reasoning"],
            })

        # Sort by match score descending
        matched_jobs.sort(key=lambda x: x["match_score"], reverse=True)
        return matched_jobs[:top_k]

    async def calculate_match_score(
        self,
        user_profile: Dict[str, Any],
        job: Dict[str, Any],
    ) -> Dict[str, Any]:
        """Calculate a match score between a user profile and a job.

        Args:
            user_profile: User profile with skills, experience, preferences.
            job: Job listing data.

        Returns:
            Match score details including overall score, matching/missing skills.
        """
        user_skills = set(
            s.lower() for s in (user_profile.get("skills") or [])
        )
        job_skills = set(
            s.lower() for s in (job.get("skills_required") or [])
        )

        matching_skills = list(user_skills & job_skills)
        missing_skills = list(job_skills - user_skills)

        # Calculate base skill match
        if job_skills:
            skill_score = len(matching_skills) / len(job_skills) * 100
        else:
            skill_score = 50.0  # Default when no skills listed

        # Adjust for experience level
        experience_bonus = self._calculate_experience_bonus(user_profile, job)

        # Adjust for location/remote preference
        location_bonus = self._calculate_location_bonus(user_profile, job)

        overall_score = min(100, skill_score + experience_bonus + location_bonus)

        return {
            "overall_score": round(overall_score, 1),
            "matching_skills": matching_skills,
            "missing_skills": missing_skills,
            "reasoning": f"Skill match: {len(matching_skills)}/{len(job_skills)} required skills",
        }

    async def semantic_search(
        self,
        query: str,
        job_descriptions: List[str],
        top_k: int = 10,
    ) -> List[int]:
        """Perform semantic search over job descriptions.

        Args:
            query: Search query (user profile summary or job preference).
            job_descriptions: List of job description texts.
            top_k: Number of top results to return.

        Returns:
            Indices of top matching job descriptions.
        """
        try:
            query_embedding = await self.ai_service.generate_embedding(query)
            # In production, compare against pre-computed job embeddings
            # For now, return first top_k indices
            return list(range(min(top_k, len(job_descriptions))))
        except Exception as e:
            logger.error(f"Semantic search failed: {e}")
            return []

    async def skill_gap_analysis(
        self,
        user_skills: List[str],
        target_role: str,
    ) -> Dict[str, Any]:
        """Analyze skill gaps for a target role.

        Args:
            user_skills: User's current skills.
            target_role: Target job role.

        Returns:
            Analysis of skill gaps with recommendations.
        """
        from app.prompts.job_matching import SKILL_GAP_PROMPT

        prompt = SKILL_GAP_PROMPT.format(
            user_skills=", ".join(user_skills),
            target_role=target_role,
        )
        try:
            analysis = await self.ai_service.generate_text(prompt=prompt)
            return {
                "target_role": target_role,
                "current_skills": user_skills,
                "analysis": analysis,
            }
        except Exception as e:
            logger.error(f"Skill gap analysis failed: {e}")
            return {
                "target_role": target_role,
                "current_skills": user_skills,
                "analysis": "Unable to perform analysis at this time.",
            }

    async def rank_by_relevance(
        self,
        jobs: List[Dict[str, Any]],
        preferences: Dict[str, Any],
    ) -> List[Dict[str, Any]]:
        """Rank jobs by relevance to user preferences.

        Args:
            jobs: List of jobs to rank.
            preferences: User preferences (location, salary, remote, etc.).

        Returns:
            Ranked list of jobs.
        """
        scored_jobs = []
        for job in jobs:
            score = 0.0

            # Salary preference
            if preferences.get("salary_min") and job.get("salary_max"):
                if job["salary_max"] >= preferences["salary_min"]:
                    score += 25.0

            # Remote preference
            if preferences.get("remote_preference") == job.get("remote_type"):
                score += 20.0

            # Location match
            if preferences.get("location") and job.get("location"):
                if preferences["location"].lower() in job["location"].lower():
                    score += 15.0

            scored_jobs.append({"job": job, "relevance_score": score})

        scored_jobs.sort(key=lambda x: x["relevance_score"], reverse=True)
        return scored_jobs

    def _calculate_experience_bonus(
        self,
        user_profile: Dict[str, Any],
        job: Dict[str, Any],
    ) -> float:
        """Calculate experience level match bonus.

        Args:
            user_profile: User profile data.
            job: Job data.

        Returns:
            Bonus score for experience match.
        """
        user_exp = user_profile.get("experience_years", 0)
        job_level = job.get("experience_level", "").lower()

        level_ranges = {
            "entry": (0, 2),
            "junior": (0, 3),
            "mid": (3, 6),
            "senior": (5, 10),
            "lead": (7, 15),
            "principal": (10, 20),
        }

        if job_level in level_ranges:
            min_exp, max_exp = level_ranges[job_level]
            if min_exp <= user_exp <= max_exp:
                return 15.0
            elif user_exp > max_exp:
                return 5.0
        return 0.0

    def _calculate_location_bonus(
        self,
        user_profile: Dict[str, Any],
        job: Dict[str, Any],
    ) -> float:
        """Calculate location preference bonus.

        Args:
            user_profile: User profile data.
            job: Job data.

        Returns:
            Bonus score for location match.
        """
        remote_pref = user_profile.get("remote_preference", "")
        job_remote = job.get("remote_type", "")

        if remote_pref and job_remote:
            if remote_pref.lower() == job_remote.lower():
                return 10.0
        return 0.0
