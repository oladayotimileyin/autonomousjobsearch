"""SendGrid API client for bulk email sending."""

import logging
from typing import Any, Dict, List, Optional

import httpx
from tenacity import retry, stop_after_attempt, wait_exponential

from app.core.config import settings

logger = logging.getLogger(__name__)


class SendGridClient:
    """SendGrid API wrapper for bulk email operations."""

    BASE_URL = "https://api.sendgrid.com/v3"

    def __init__(self) -> None:
        """Initialize the SendGrid client."""
        self.api_key = settings.SENDGRID_API_KEY
        self.from_email = settings.FROM_EMAIL

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
    )
    async def send_email(
        self,
        to: str,
        subject: str,
        html_content: str,
        from_email: Optional[str] = None,
        categories: Optional[List[str]] = None,
    ) -> Dict[str, Any]:
        """Send an email via SendGrid.

        Args:
            to: Recipient email.
            subject: Email subject.
            html_content: HTML body.
            from_email: Sender email.
            categories: Email categories for analytics.

        Returns:
            Send result.
        """
        try:
            payload: Dict[str, Any] = {
                "personalizations": [{"to": [{"email": to}]}],
                "from": {"email": from_email or self.from_email},
                "subject": subject,
                "content": [{"type": "text/html", "value": html_content}],
            }
            if categories:
                payload["categories"] = categories

            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.BASE_URL}/mail/send",
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json",
                    },
                    json=payload,
                    timeout=30.0,
                )
                response.raise_for_status()
                return {"status": "sent", "status_code": response.status_code}
        except Exception as e:
            logger.error(f"SendGrid email send failed: {e}")
            raise

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
    )
    async def send_batch(
        self,
        recipients: List[Dict[str, str]],
        subject: str,
        html_content: str,
    ) -> Dict[str, Any]:
        """Send batch emails via SendGrid.

        Args:
            recipients: List of recipient dicts with 'email' and optional 'name'.
            subject: Email subject.
            html_content: HTML body.

        Returns:
            Batch send result.
        """
        try:
            personalizations = [
                {"to": [{"email": r["email"], "name": r.get("name", "")}]}
                for r in recipients
            ]
            payload = {
                "personalizations": personalizations,
                "from": {"email": self.from_email},
                "subject": subject,
                "content": [{"type": "text/html", "value": html_content}],
            }
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.BASE_URL}/mail/send",
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json",
                    },
                    json=payload,
                    timeout=60.0,
                )
                response.raise_for_status()
                return {"status": "sent", "count": len(recipients)}
        except Exception as e:
            logger.error(f"SendGrid batch send failed: {e}")
            raise
