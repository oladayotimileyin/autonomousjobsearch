"""Anthropic Claude API client with retry logic."""

import logging
from typing import Any, Dict, Optional

import httpx
from tenacity import retry, stop_after_attempt, wait_exponential

from app.core.config import settings

logger = logging.getLogger(__name__)


class ClaudeClient:
    """Anthropic Claude API wrapper with retry and error handling."""

    BASE_URL = "https://api.anthropic.com/v1"

    def __init__(self) -> None:
        """Initialize the Claude client."""
        self.api_key = settings.ANTHROPIC_API_KEY
        self.default_model = settings.ANTHROPIC_MODEL

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
    )
    async def create_message(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        model: Optional[str] = None,
        max_tokens: int = 2000,
        temperature: float = 0.7,
    ) -> Dict[str, Any]:
        """Create a message completion with Claude.

        Args:
            prompt: User message content.
            system_prompt: Optional system prompt.
            model: Model to use.
            max_tokens: Max response tokens.
            temperature: Sampling temperature.

        Returns:
            Response dict with 'content' and 'usage' keys.

        Raises:
            Exception: If the API call fails after retries.
        """
        try:
            payload: Dict[str, Any] = {
                "model": model or self.default_model,
                "max_tokens": max_tokens,
                "temperature": temperature,
                "messages": [{"role": "user", "content": prompt}],
            }
            if system_prompt:
                payload["system"] = system_prompt

            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.BASE_URL}/messages",
                    headers={
                        "x-api-key": self.api_key,
                        "anthropic-version": "2024-01-01",
                        "Content-Type": "application/json",
                    },
                    json=payload,
                    timeout=60.0,
                )
                response.raise_for_status()
                data = response.json()

                content = ""
                if data.get("content"):
                    content = data["content"][0].get("text", "")

                return {
                    "content": content,
                    "usage": data.get("usage", {}),
                    "model": data.get("model", ""),
                }
        except httpx.HTTPStatusError as e:
            logger.error(f"Claude API error: {e.response.status_code}")
            raise
        except Exception as e:
            logger.error(f"Claude request failed: {e}")
            raise
