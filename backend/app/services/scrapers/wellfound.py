"""Wellfound (formerly AngelList) job scraper."""

import logging
from typing import Any, Dict, List, Optional

from app.services.scrapers.base import BaseScraper

logger = logging.getLogger(__name__)


class WellfoundScraper(BaseScraper):
    """Scraper for Wellfound startup job listings."""

    def __init__(self) -> None:
        """Initialize the Wellfound scraper."""
        super().__init__(source_name="wellfound", rate_limit_delay=2.0)

    async def scrape(
        self,
        query: str,
        location: Optional[str] = None,
        remote_only: bool = False,
        max_results: int = 25,
    ) -> List[Dict[str, Any]]:
        """Scrape jobs from Wellfound.

        Args:
            query: Search query.
            location: Location filter.
            remote_only: Only return remote jobs.
            max_results: Maximum results.

        Returns:
            List of job data from Wellfound.
        """
        await self.handle_rate_limit()
        logger.info(f"Wellfound scrape: query={query}, location={location}")
        return []

    async def parse_job(self, raw_data: Any) -> Dict[str, Any]:
        """Parse Wellfound job data.

        Args:
            raw_data: Raw Wellfound job data.

        Returns:
            Standardized job dictionary.
        """
        return self.normalize({
            "title": raw_data.get("title", ""),
            "company": raw_data.get("startup", {}).get("name", ""),
            "location": raw_data.get("location", ""),
            "description": raw_data.get("description", ""),
            "salary_min": raw_data.get("salary_min"),
            "salary_max": raw_data.get("salary_max"),
            "remote_type": "remote" if raw_data.get("remote") else "onsite",
            "url": raw_data.get("url", ""),
        })
