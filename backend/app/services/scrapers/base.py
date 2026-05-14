"""Base scraper abstract class."""

import asyncio
import logging
from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


class BaseScraper(ABC):
    """Abstract base class for all job scrapers."""

    def __init__(self, source_name: str, rate_limit_delay: float = 1.0) -> None:
        """Initialize the base scraper.

        Args:
            source_name: Name of the job source.
            rate_limit_delay: Minimum seconds between requests.
        """
        self.source_name = source_name
        self.rate_limit_delay = rate_limit_delay
        self._last_request_time: float = 0

    @abstractmethod
    async def scrape(
        self,
        query: str,
        location: Optional[str] = None,
        remote_only: bool = False,
        max_results: int = 25,
    ) -> List[Dict[str, Any]]:
        """Scrape jobs from the source.

        Args:
            query: Search query.
            location: Location filter.
            remote_only: Only return remote jobs.
            max_results: Maximum results to return.

        Returns:
            List of raw job data dictionaries.
        """
        pass

    @abstractmethod
    async def parse_job(self, raw_data: Any) -> Dict[str, Any]:
        """Parse raw job data into a standardized format.

        Args:
            raw_data: Raw data from the source.

        Returns:
            Standardized job dictionary.
        """
        pass

    def normalize(self, job: Dict[str, Any]) -> Dict[str, Any]:
        """Normalize job data to standard fields.

        Args:
            job: Raw job data.

        Returns:
            Normalized job data.
        """
        return {
            "title": job.get("title", "").strip(),
            "company": job.get("company", "").strip(),
            "location": job.get("location", "").strip(),
            "description": job.get("description", ""),
            "requirements": job.get("requirements", ""),
            "salary_min": job.get("salary_min"),
            "salary_max": job.get("salary_max"),
            "salary_currency": job.get("salary_currency", "USD"),
            "job_type": job.get("job_type"),
            "remote_type": job.get("remote_type"),
            "experience_level": job.get("experience_level"),
            "skills_required": job.get("skills_required", []),
            "url": job.get("url", ""),
            "posted_date": job.get("posted_date"),
            "source": self.source_name,
        }

    async def handle_rate_limit(self) -> None:
        """Enforce rate limiting between requests."""
        import time

        elapsed = time.time() - self._last_request_time
        if elapsed < self.rate_limit_delay:
            await asyncio.sleep(self.rate_limit_delay - elapsed)
        self._last_request_time = time.time()
