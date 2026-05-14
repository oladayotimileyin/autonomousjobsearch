"""Job aggregator service orchestrating all scrapers."""

import logging
from typing import Any, Dict, List, Optional

from app.core.config import settings

logger = logging.getLogger(__name__)


class JobAggregator:
    """Orchestrates job scraping from multiple sources and normalizes results."""

    def __init__(self) -> None:
        """Initialize the job aggregator with configured scrapers."""
        self._scrapers: Dict[str, Any] = {}
        self._initialize_scrapers()

    def _initialize_scrapers(self) -> None:
        """Initialize all available scraper instances."""
        from app.services.scrapers.indeed import IndeedScraper
        from app.services.scrapers.linkedin import LinkedInScraper
        from app.services.scrapers.remoteok import RemoteOKScraper
        from app.services.scrapers.upwork import UpworkScraper
        from app.services.scrapers.weworkremotely import WeWorkRemotelyScraper
        from app.services.scrapers.wellfound import WellfoundScraper

        self._scrapers = {
            "linkedin": LinkedInScraper(),
            "indeed": IndeedScraper(),
            "wellfound": WellfoundScraper(),
            "remoteok": RemoteOKScraper(),
            "upwork": UpworkScraper(),
            "weworkremotely": WeWorkRemotelyScraper(),
        }

    async def search_jobs(
        self,
        query: str,
        location: Optional[str] = None,
        remote_only: bool = False,
        sources: Optional[List[str]] = None,
        max_results: int = 50,
    ) -> List[Dict[str, Any]]:
        """Search for jobs across all configured sources.

        Args:
            query: Search query string.
            location: Location filter.
            remote_only: Only include remote jobs.
            sources: Specific sources to search. Defaults to all.
            max_results: Maximum results to return.

        Returns:
            List of normalized job data dictionaries.
        """
        all_jobs: List[Dict[str, Any]] = []
        target_scrapers = (
            {k: v for k, v in self._scrapers.items() if k in sources}
            if sources
            else self._scrapers
        )

        for source_name, scraper in target_scrapers.items():
            try:
                jobs = await scraper.scrape(
                    query=query,
                    location=location,
                    remote_only=remote_only,
                )
                for job in jobs:
                    job["source"] = source_name
                all_jobs.extend(jobs)
            except Exception as e:
                logger.error(f"Scraper {source_name} failed: {e}")
                continue

        # Deduplicate and normalize
        deduplicated = self.deduplicate(all_jobs)
        normalized = [self.normalize_job_data(job) for job in deduplicated]

        return normalized[:max_results]

    async def aggregate_from_all_sources(
        self,
        query: str,
        filters: Optional[Dict[str, Any]] = None,
    ) -> List[Dict[str, Any]]:
        """Aggregate jobs from all available sources.

        Args:
            query: Search query.
            filters: Additional filters to apply.

        Returns:
            Aggregated and deduplicated job listings.
        """
        location = filters.get("location") if filters else None
        remote_only = filters.get("remote_only", False) if filters else False

        return await self.search_jobs(
            query=query,
            location=location,
            remote_only=remote_only,
        )

    def deduplicate(self, jobs: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Remove duplicate job listings based on title and company.

        Args:
            jobs: List of job data dictionaries.

        Returns:
            Deduplicated list.
        """
        seen = set()
        unique_jobs = []
        for job in jobs:
            key = (
                job.get("title", "").lower().strip(),
                job.get("company", "").lower().strip(),
            )
            if key not in seen:
                seen.add(key)
                unique_jobs.append(job)
        return unique_jobs

    def normalize_job_data(self, job: Dict[str, Any]) -> Dict[str, Any]:
        """Normalize job data to a standard format.

        Args:
            job: Raw job data from a scraper.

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
            "source": job.get("source"),
            "source_url": job.get("url") or job.get("source_url"),
            "posted_date": job.get("posted_date"),
        }
