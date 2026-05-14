"""Lead scoring service."""

import logging
from typing import Any, Dict, List

from app.services.ai_service import AIService

logger = logging.getLogger(__name__)


class LeadScorer:
    """Scores leads based on relevance and buying intent."""

    def __init__(self) -> None:
        """Initialize the lead scorer."""
        self.ai_service = AIService()

    async def score_lead(self, lead: Dict[str, Any]) -> Dict[str, Any]:
        """Score a single lead.

        Args:
            lead: Lead data to score.

        Returns:
            Score result with factors breakdown.
        """
        factors = {
            "title_relevance": self._score_title(lead.get("title", "")),
            "company_size": self._score_company(lead.get("enrichment_data", {})),
            "engagement_history": 0,
            "email_verified": 20 if lead.get("is_verified") else 0,
            "completeness": self._score_completeness(lead),
        }

        total_score = sum(factors.values())
        total_score = max(0, min(100, total_score))

        return {
            "lead_id": lead.get("id"),
            "score": total_score,
            "factors": factors,
            "scoring_model": "v1_basic",
        }

    async def calculate_buying_intent(
        self, lead: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Calculate buying intent signals for a lead.

        Args:
            lead: Lead data.

        Returns:
            Intent signals and score.
        """
        intent_signals = []
        intent_score = 0

        # Check for relevant job title
        title = lead.get("title", "").lower()
        if any(kw in title for kw in ["hiring", "recruiting", "talent"]):
            intent_signals.append("hiring_role")
            intent_score += 30

        # Check company growth signals
        enrichment = lead.get("enrichment_data", {})
        if enrichment.get("company_info", {}).get("is_hiring"):
            intent_signals.append("company_hiring")
            intent_score += 25

        return {
            "intent_score": min(100, intent_score),
            "signals": intent_signals,
        }

    async def assess_relevance(
        self,
        lead: Dict[str, Any],
        target_criteria: Dict[str, Any],
    ) -> float:
        """Assess how relevant a lead is to target criteria.

        Args:
            lead: Lead data.
            target_criteria: Target matching criteria.

        Returns:
            Relevance score from 0 to 100.
        """
        score = 0.0

        # Title match
        target_titles = target_criteria.get("titles", [])
        if lead.get("title"):
            for target in target_titles:
                if target.lower() in lead["title"].lower():
                    score += 30
                    break

        # Company match
        target_companies = target_criteria.get("companies", [])
        if lead.get("company"):
            for company in target_companies:
                if company.lower() in lead["company"].lower():
                    score += 30
                    break

        # Industry match
        target_industries = target_criteria.get("industries", [])
        enrichment = lead.get("enrichment_data", {})
        lead_industry = enrichment.get("company_info", {}).get("industry", "")
        if lead_industry:
            for industry in target_industries:
                if industry.lower() in lead_industry.lower():
                    score += 20
                    break

        return min(100, score)

    async def batch_score(
        self, leads: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """Score multiple leads in batch.

        Args:
            leads: List of leads to score.

        Returns:
            List of score results.
        """
        results = []
        for lead in leads:
            try:
                score_result = await self.score_lead(lead)
                results.append(score_result)
            except Exception as e:
                logger.error(f"Failed to score lead: {e}")
                results.append({
                    "lead_id": lead.get("id"),
                    "score": 0,
                    "factors": {},
                    "error": str(e),
                })
        return results

    def _score_title(self, title: str) -> int:
        """Score based on job title relevance.

        Args:
            title: Job title.

        Returns:
            Score from 0-30.
        """
        high_value_titles = [
            "cto", "vp engineering", "head of engineering",
            "hiring manager", "director", "founder", "ceo",
        ]
        title_lower = title.lower()
        for hv_title in high_value_titles:
            if hv_title in title_lower:
                return 30
        if title:
            return 15
        return 0

    def _score_company(self, enrichment_data: Dict[str, Any]) -> int:
        """Score based on company data.

        Args:
            enrichment_data: Enrichment data about the company.

        Returns:
            Score from 0-25.
        """
        company_info = enrichment_data.get("company_info", {})
        if company_info.get("employee_count", 0) > 50:
            return 25
        if company_info.get("employee_count", 0) > 10:
            return 15
        return 5

    def _score_completeness(self, lead: Dict[str, Any]) -> int:
        """Score based on data completeness.

        Args:
            lead: Lead data.

        Returns:
            Score from 0-25.
        """
        score = 0
        if lead.get("email"):
            score += 10
        if lead.get("linkedin_url"):
            score += 5
        if lead.get("company"):
            score += 5
        if lead.get("title"):
            score += 5
        return min(25, score)
