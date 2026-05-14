"""Lead discovery service for finding potential contacts."""

import logging
from typing import Any, Dict, List, Optional

from app.core.config import settings

logger = logging.getLogger(__name__)


class LeadFinder:
    """Multi-source lead discovery and aggregation service."""

    def __init__(self) -> None:
        """Initialize the lead finder."""
        pass

    async def find_leads(
        self,
        target_companies: Optional[List[str]] = None,
        target_titles: Optional[List[str]] = None,
        target_industries: Optional[List[str]] = None,
        location: Optional[str] = None,
        max_results: int = 50,
    ) -> List[Dict[str, Any]]:
        """Find leads based on target criteria.

        Args:
            target_companies: Companies to find leads at.
            target_titles: Job titles to target.
            target_industries: Industries to search.
            location: Geographic location filter.
            max_results: Maximum leads to return.

        Returns:
            List of discovered leads.
        """
        all_leads: List[Dict[str, Any]] = []

        if target_companies:
            for company in target_companies:
                leads = await self.search_by_criteria(
                    company=company,
                    titles=target_titles,
                    location=location,
                )
                all_leads.extend(leads)

        # Filter and deduplicate
        filtered = self.filter_and_rank(all_leads)
        return filtered[:max_results]

    async def search_by_criteria(
        self,
        company: Optional[str] = None,
        titles: Optional[List[str]] = None,
        location: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        """Search for leads matching specific criteria.

        Args:
            company: Company name to search.
            titles: Job titles to look for.
            location: Location filter.

        Returns:
            List of matching leads.
        """
        leads: List[Dict[str, Any]] = []

        # Try Apollo.io
        try:
            from app.services.integrations.apollo_client import ApolloClient

            apollo = ApolloClient()
            apollo_leads = await apollo.search_people(
                company=company,
                titles=titles,
                location=location,
            )
            leads.extend(apollo_leads)
        except Exception as e:
            logger.warning(f"Apollo search failed: {e}")

        return leads

    async def aggregate_sources(
        self,
        criteria: Dict[str, Any],
    ) -> List[Dict[str, Any]]:
        """Aggregate leads from multiple data sources.

        Args:
            criteria: Search criteria.

        Returns:
            Aggregated leads from all sources.
        """
        all_leads: List[Dict[str, Any]] = []
        # In production, aggregate from Apollo, LinkedIn, Hunter, etc.
        return all_leads

    def filter_and_rank(
        self,
        leads: List[Dict[str, Any]],
    ) -> List[Dict[str, Any]]:
        """Filter and rank leads by quality.

        Args:
            leads: Raw leads list.

        Returns:
            Filtered and ranked leads.
        """
        # Remove duplicates by email
        seen_emails: set = set()
        unique_leads = []
        for lead in leads:
            email = lead.get("email", "")
            if email and email not in seen_emails:
                seen_emails.add(email)
                unique_leads.append(lead)
            elif not email:
                unique_leads.append(lead)

        return unique_leads
