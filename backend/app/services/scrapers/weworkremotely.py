"""WeWorkRemotely job scraper."""

import logging
from typing import Any, Dict, List, Optional

from app.services.scrapers.base import BaseScraper

logger = logging.getLogger(__name__)


class WeWorkRemotelyScraper(BaseScraper):
    """Scraper for WeWorkRemotely job listings."""

    def __init__(self) -> None:
        """Initialize the WeWorkRemotely scraper."""
        super().__init__(source_name="weworkremotely", rate_limit_delay=1.0)

    async def scrape(
        self,
        query: str,
        location: Optional[str] = None,
        remote_only: bool = False,
        max_results: int = 25,
    ) -> List[Dict[str, Any]]:
        """Scrape jobs from WeWorkRemotely.

        Args:
            query: Search query.
            location: Location filter.
            remote_only: Only return remote jobs.
            max_results: Maximum results.

        Returns:
            List of job data from WeWorkRemotely.
        """
        await self.handle_rate_limit()
        logger.info(f"WeWorkRemotely scrape: query={query}")
        return []

    async def parse_job(self, raw_data: Any) -> Dict[str, Any]:
        """Parse WeWorkRemotely job data.

        Args:
            raw_data: Raw WeWorkRemotely data.

        Returns:
            Standardized job dictionary.
        """
        return self.normalize({
            "title": raw_data.get("title", ""),
            "company": raw_data.get("company", ""),
            "location": "Remote",
            "description": raw_data.get("description", ""),
            "remote_type": "remote",
            "url": raw_data.get("url", ""),
        })
