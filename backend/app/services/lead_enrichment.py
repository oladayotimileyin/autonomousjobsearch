"""Lead enrichment service using external data providers."""

import logging
from typing import Any, Dict, List, Optional

from app.core.config import settings

logger = logging.getLogger(__name__)


class LeadEnrichment:
    """Enriches lead data using Apollo, Hunter, Clearbit, and other services."""

    def __init__(self) -> None:
        """Initialize the lead enrichment service."""
        pass

    async def enrich_lead(
        self,
        lead: Dict[str, Any],
        enrich_email: bool = True,
        enrich_company: bool = True,
        enrich_social: bool = True,
    ) -> Dict[str, Any]:
        """Enrich a lead with additional data from external sources.

        Args:
            lead: Lead data to enrich.
            enrich_email: Whether to find/verify email.
            enrich_company: Whether to get company info.
            enrich_social: Whether to get social profiles.

        Returns:
            Enriched lead data.
        """
        enrichment_data: Dict[str, Any] = {}

        if enrich_email and not lead.get("email"):
            email = await self.get_email(
                name=lead.get("name", ""),
                company=lead.get("company", ""),
            )
            if email:
                enrichment_data["email"] = email

        if enrich_company and lead.get("company"):
            company_info = await self.get_company_info(lead["company"])
            if company_info:
                enrichment_data["company_info"] = company_info

        if enrich_social:
            social = await self.get_social_profiles(lead)
            if social:
                enrichment_data["social_profiles"] = social

        return {**lead, "enrichment_data": enrichment_data, "is_verified": bool(enrichment_data)}

    async def get_email(self, name: str, company: str) -> Optional[str]:
        """Find email address for a person at a company.

        Args:
            name: Person's full name.
            company: Company name or domain.

        Returns:
            Email address if found, None otherwise.
        """
        try:
            from app.services.integrations.hunter_client import HunterClient

            hunter = HunterClient()
            result = await hunter.find_email(name=name, domain=company)
            return result.get("email")
        except Exception as e:
            logger.warning(f"Email finding failed: {e}")
            return None

    async def get_company_info(self, company: str) -> Optional[Dict[str, Any]]:
        """Get company information from Clearbit.

        Args:
            company: Company name or domain.

        Returns:
            Company information if found.
        """
        try:
            from app.services.integrations.clearbit_client import ClearbitClient

            clearbit = ClearbitClient()
            return await clearbit.get_company(domain=company)
        except Exception as e:
            logger.warning(f"Company info fetch failed: {e}")
            return None

    async def get_social_profiles(
        self, lead: Dict[str, Any]
    ) -> Optional[Dict[str, str]]:
        """Get social media profiles for a lead.

        Args:
            lead: Lead data with name and company.

        Returns:
            Dictionary of social profile URLs.
        """
        profiles: Dict[str, str] = {}
        if lead.get("linkedin_url"):
            profiles["linkedin"] = lead["linkedin_url"]
        return profiles if profiles else None

    async def batch_enrich(
        self, leads: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """Batch enrich multiple leads.

        Args:
            leads: List of leads to enrich.

        Returns:
            List of enriched leads.
        """
        enriched: List[Dict[str, Any]] = []
        for lead in leads:
            try:
                enriched_lead = await self.enrich_lead(lead)
                enriched.append(enriched_lead)
            except Exception as e:
                logger.error(f"Failed to enrich lead {lead.get('name')}: {e}")
                enriched.append(lead)
        return enriched
