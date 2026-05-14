"""Hunter.io API client for email finding and verification."""

import logging
from typing import Any, Dict, Optional

import httpx
from tenacity import retry, stop_after_attempt, wait_exponential

from app.core.config import settings

logger = logging.getLogger(__name__)


class HunterClient:
    """Hunter.io API wrapper for email discovery and verification."""

    BASE_URL = "https://api.hunter.io/v2"

    def __init__(self) -> None:
        """Initialize the Hunter.io client."""
        self.api_key = settings.HUNTER_API_KEY

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
    )
    async def find_email(
        self,
        name: str,
        domain: str,
    ) -> Dict[str, Any]:
        """Find an email address for a person at a company.

        Args:
            name: Person's full name.
            domain: Company domain.

        Returns:
            Dict with email and confidence score.
        """
        try:
            parts = name.split(" ", 1)
            first_name = parts[0]
            last_name = parts[1] if len(parts) > 1 else ""

            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.BASE_URL}/email-finder",
                    params={
                        "domain": domain,
                        "first_name": first_name,
                        "last_name": last_name,
                        "api_key": self.api_key,
                    },
                    timeout=30.0,
                )
                response.raise_for_status()
                data = response.json()
                result = data.get("data", {})
                return {
                    "email": result.get("email"),
                    "confidence": result.get("confidence", 0),
                }
        except Exception as e:
            logger.error(f"Hunter email find failed: {e}")
            raise

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
    )
    async def verify_email(self, email: str) -> Dict[str, Any]:
        """Verify an email address.

        Args:
            email: Email address to verify.

        Returns:
            Verification result with status and score.
        """
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.BASE_URL}/email-verifier",
                    params={"email": email, "api_key": self.api_key},
                    timeout=30.0,
                )
                response.raise_for_status()
                data = response.json()
                result = data.get("data", {})
                return {
                    "status": result.get("status"),
                    "score": result.get("score", 0),
                    "is_deliverable": result.get("result") == "deliverable",
                }
        except Exception as e:
            logger.error(f"Hunter email verify failed: {e}")
            raise
