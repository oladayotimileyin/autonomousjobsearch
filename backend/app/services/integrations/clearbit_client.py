"""Clearbit API client for company and person enrichment."""

import logging
from typing import Any, Dict, Optional

import httpx
from tenacity import retry, stop_after_attempt, wait_exponential

from app.core.config import settings

logger = logging.getLogger(__name__)


class ClearbitClient:
    """Clearbit API wrapper for enrichment data."""

    BASE_URL = "https://company.clearbit.com/v2"

    def __init__(self) -> None:
        """Initialize the Clearbit client."""
        self.api_key = settings.CLEARBIT_API_KEY

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
    )
    async def get_company(self, domain: str) -> Dict[str, Any]:
        """Get company information by domain.

        Args:
            domain: Company domain name.

        Returns:
            Company data including size, industry, location.
        """
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.BASE_URL}/companies/find",
                    params={"domain": domain},
                    headers={"Authorization": f"Bearer {self.api_key}"},
                    timeout=30.0,
                )
                response.raise_for_status()
                data = response.json()
                return {
                    "name": data.get("name"),
                    "domain": data.get("domain"),
                    "industry": data.get("category", {}).get("industry"),
                    "employee_count": data.get("metrics", {}).get("employees"),
                    "location": data.get("geo", {}).get("city"),
                    "description": data.get("description"),
                    "tech": data.get("tech", []),
                }
        except Exception as e:
            logger.error(f"Clearbit company lookup failed: {e}")
            raise
