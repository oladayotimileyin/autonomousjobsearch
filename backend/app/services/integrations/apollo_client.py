"""Apollo.io API client for lead discovery and enrichment."""

import logging
from typing import Any, Dict, List, Optional

import httpx
from tenacity import retry, stop_after_attempt, wait_exponential

from app.core.config import settings

logger = logging.getLogger(__name__)


class ApolloClient:
    """Apollo.io API wrapper for people and company search."""

    BASE_URL = "https://api.apollo.io/v1"

    def __init__(self) -> None:
        """Initialize the Apollo client."""
        self.api_key = settings.APOLLO_API_KEY

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
    )
    async def search_people(
        self,
        company: Optional[str] = None,
        titles: Optional[List[str]] = None,
        location: Optional[str] = None,
        page: int = 1,
        per_page: int = 25,
    ) -> List[Dict[str, Any]]:
        """Search for people/contacts on Apollo.

        Args:
            company: Company name or domain.
            titles: Job titles to filter.
            location: Location filter.
            page: Page number.
            per_page: Results per page.

        Returns:
            List of people results.
        """
        try:
            payload: Dict[str, Any] = {
                "page": page,
                "per_page": per_page,
            }
            if company:
                payload["q_organization_name"] = company
            if titles:
                payload["person_titles"] = titles
            if location:
                payload["person_locations"] = [location]

            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.BASE_URL}/mixed_people/search",
                    headers={
                        "Content-Type": "application/json",
                        "Cache-Control": "no-cache",
                    },
                    json={**payload, "api_key": self.api_key},
                    timeout=30.0,
                )
                response.raise_for_status()
                data = response.json()
                return data.get("people", [])
        except Exception as e:
            logger.error(f"Apollo people search failed: {e}")
            raise

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
    )
    async def enrich_person(self, email: str) -> Dict[str, Any]:
        """Enrich a person by email.

        Args:
            email: Person's email address.

        Returns:
            Enriched person data.
        """
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.BASE_URL}/people/match",
                    json={"api_key": self.api_key, "email": email},
                    timeout=30.0,
                )
                response.raise_for_status()
                data = response.json()
                return data.get("person", {})
        except Exception as e:
            logger.error(f"Apollo person enrichment failed: {e}")
            raise
