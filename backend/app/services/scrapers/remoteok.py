"""RemoteOK job scraper."""

import logging
from typing import Any, Dict, List, Optional

from app.services.scrapers.base import BaseScraper

logger = logging.getLogger(__name__)


class RemoteOKScraper(BaseScraper):
    """Scraper for RemoteOK job listings."""

    def __init__(self) -> None:
        """Initialize the RemoteOK scraper."""
        super().__init__(source_name="remoteok", rate_limit_delay=1.0)

    async def scrape(
        self,
        query: str,
        location: Optional[str] = None,
        remote_only: bool = False,
        max_results: int = 25,
    ) -> List[Dict[str, Any]]:
        """Scrape jobs from RemoteOK.

        Args:
            query: Search query.
            location: Location filter.
            remote_only: Only return remote jobs.
            max_results: Maximum results.

        Returns:
            List of job data from RemoteOK.
        """
        await self.handle_rate_limit()
        logger.info(f"RemoteOK scrape: query={query}")
        return []

    async def parse_job(self, raw_data: Any) -> Dict[str, Any]:
        """Parse RemoteOK job data.

        Args:
            raw_data: Raw RemoteOK job data.

        Returns:
            Standardized job dictionary.
        """
        return self.normalize({
            "title": raw_data.get("position", ""),
            "company": raw_data.get("company", ""),
            "location": "Remote",
            "description": raw_data.get("description", ""),
            "remote_type": "remote",
            "skills_required": raw_data.get("tags", []),
            "url": raw_data.get("url", ""),
        })
