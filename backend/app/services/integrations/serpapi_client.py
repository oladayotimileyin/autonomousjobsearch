"""SerpAPI client for Google search and job listings."""

import logging
from typing import Any, Dict, List, Optional

import httpx
from tenacity import retry, stop_after_attempt, wait_exponential

from app.core.config import settings

logger = logging.getLogger(__name__)


class SerpAPIClient:
    """SerpAPI wrapper for search engine results and job listings."""

    BASE_URL = "https://serpapi.com"

    def __init__(self) -> None:
        """Initialize the SerpAPI client."""
        self.api_key = settings.SERPAPI_API_KEY

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
    )
    async def search_jobs(
        self,
        query: str,
        location: Optional[str] = None,
        engine: str = "google_jobs",
    ) -> List[Dict[str, Any]]:
        """Search for jobs using SerpAPI.

        Args:
            query: Search query.
            location: Location filter.
            engine: Search engine to use.

        Returns:
            List of job results.
        """
        try:
            params = {
                "api_key": self.api_key,
                "engine": engine,
                "q": query,
            }
            if location:
                params["location"] = location

            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.BASE_URL}/search",
                    params=params,
                    timeout=30.0,
                )
                response.raise_for_status()
                data = response.json()
                return data.get("jobs_results", [])
        except Exception as e:
            logger.error(f"SerpAPI search failed: {e}")
            raise

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
    )
    async def search_google(
        self,
        query: str,
        num_results: int = 10,
    ) -> List[Dict[str, Any]]:
        """Perform a Google search.

        Args:
            query: Search query.
            num_results: Number of results.

        Returns:
            List of search results.
        """
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.BASE_URL}/search",
                    params={
                        "api_key": self.api_key,
                        "engine": "google",
                        "q": query,
                        "num": num_results,
                    },
                    timeout=30.0,
                )
                response.raise_for_status()
                data = response.json()
                return data.get("organic_results", [])
        except Exception as e:
            logger.error(f"Google search failed: {e}")
            raise
