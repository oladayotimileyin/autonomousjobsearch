"""Indeed job scraper."""

import logging
from typing import Any, Dict, List, Optional

from app.services.scrapers.base import BaseScraper

logger = logging.getLogger(__name__)


class IndeedScraper(BaseScraper):
    """Scraper for Indeed job listings."""

    def __init__(self) -> None:
        """Initialize the Indeed scraper."""
        super().__init__(source_name="indeed", rate_limit_delay=1.5)

    async def scrape(
        self,
        query: str,
        location: Optional[str] = None,
        remote_only: bool = False,
        max_results: int = 25,
    ) -> List[Dict[str, Any]]:
        """Scrape jobs from Indeed.

        Args:
            query: Search query.
            location: Location filter.
            remote_only: Only return remote jobs.
            max_results: Maximum results.

        Returns:
            List of job data from Indeed.
        """
        await self.handle_rate_limit()
        logger.info(f"Indeed scrape: query={query}, location={location}")
        return []

    async def parse_job(self, raw_data: Any) -> Dict[str, Any]:
        """Parse Indeed job data.

        Args:
            raw_data: Raw Indeed job data.

        Returns:
            Standardized job dictionary.
        """
        return self.normalize({
            "title": raw_data.get("title", ""),
            "company": raw_data.get("company", ""),
            "location": raw_data.get("location", ""),
            "description": raw_data.get("description", ""),
            "salary_min": raw_data.get("salary_min"),
            "salary_max": raw_data.get("salary_max"),
            "url": raw_data.get("url", ""),
        })
