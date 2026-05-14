"""Browserbase API client for browser automation."""

import logging
from typing import Any, Dict, Optional

import httpx
from tenacity import retry, stop_after_attempt, wait_exponential

from app.core.config import settings

logger = logging.getLogger(__name__)


class BrowserbaseClient:
    """Browserbase API wrapper for headless browser automation."""

    BASE_URL = "https://www.browserbase.com/v1"

    def __init__(self) -> None:
        """Initialize the Browserbase client."""
        self.api_key = settings.BROWSERBASE_API_KEY
        self.project_id = settings.BROWSERBASE_PROJECT_ID

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
    )
    async def create_session(self) -> Dict[str, Any]:
        """Create a new browser session.

        Returns:
            Session data with ID and connection details.
        """
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.BASE_URL}/sessions",
                    headers={
                        "x-bb-api-key": self.api_key,
                        "Content-Type": "application/json",
                    },
                    json={"projectId": self.project_id},
                    timeout=30.0,
                )
                response.raise_for_status()
                return response.json()
        except Exception as e:
            logger.error(f"Browserbase session creation failed: {e}")
            raise

    async def navigate(
        self,
        session_id: str,
        url: str,
    ) -> Dict[str, Any]:
        """Navigate to a URL in a browser session.

        Args:
            session_id: Browser session ID.
            url: URL to navigate to.

        Returns:
            Navigation result.
        """
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.BASE_URL}/sessions/{session_id}/navigate",
                    headers={"x-bb-api-key": self.api_key},
                    json={"url": url},
                    timeout=60.0,
                )
                response.raise_for_status()
                return response.json()
        except Exception as e:
            logger.error(f"Browserbase navigation failed: {e}")
            raise

    async def get_page_content(
        self,
        session_id: str,
    ) -> str:
        """Get the current page content.

        Args:
            session_id: Browser session ID.

        Returns:
            Page HTML content.
        """
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.BASE_URL}/sessions/{session_id}/content",
                    headers={"x-bb-api-key": self.api_key},
                    timeout=30.0,
                )
                response.raise_for_status()
                return response.text
        except Exception as e:
            logger.error(f"Browserbase content fetch failed: {e}")
            raise

    async def close_session(self, session_id: str) -> None:
        """Close a browser session.

        Args:
            session_id: Browser session ID to close.
        """
        try:
            async with httpx.AsyncClient() as client:
                await client.delete(
                    f"{self.BASE_URL}/sessions/{session_id}",
                    headers={"x-bb-api-key": self.api_key},
                    timeout=10.0,
                )
        except Exception as e:
            logger.warning(f"Failed to close Browserbase session: {e}")
