"""Resend API client for transactional email."""

import logging
from typing import Any, Dict, List, Optional

import httpx
from tenacity import retry, stop_after_attempt, wait_exponential

from app.core.config import settings

logger = logging.getLogger(__name__)


class ResendClient:
    """Resend API wrapper for sending transactional emails."""

    BASE_URL = "https://api.resend.com"

    def __init__(self) -> None:
        """Initialize the Resend client."""
        self.api_key = settings.RESEND_API_KEY
        self.from_email = settings.FROM_EMAIL

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
    )
    async def send_email(
        self,
        to: str,
        subject: str,
        html: str,
        from_email: Optional[str] = None,
        reply_to: Optional[str] = None,
        tags: Optional[List[Dict[str, str]]] = None,
    ) -> Dict[str, Any]:
        """Send a transactional email.

        Args:
            to: Recipient email address.
            subject: Email subject.
            html: HTML email body.
            from_email: Sender email (defaults to configured).
            reply_to: Reply-to address.
            tags: Email tags for tracking.

        Returns:
            Send result with message ID.
        """
        try:
            payload: Dict[str, Any] = {
                "from": from_email or self.from_email,
                "to": [to],
                "subject": subject,
                "html": html,
            }
            if reply_to:
                payload["reply_to"] = reply_to
            if tags:
                payload["tags"] = tags

            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.BASE_URL}/emails",
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json",
                    },
                    json=payload,
                    timeout=30.0,
                )
                response.raise_for_status()
                return response.json()
        except Exception as e:
            logger.error(f"Resend email send failed: {e}")
            raise
