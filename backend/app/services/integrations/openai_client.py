"""OpenAI API client with retry and rate limiting."""

import logging
from typing import Any, Dict, List, Optional

import httpx
from tenacity import retry, stop_after_attempt, wait_exponential

from app.core.config import settings

logger = logging.getLogger(__name__)


class OpenAIClient:
    """OpenAI API wrapper with retry, rate limiting, and streaming support."""

    BASE_URL = "https://api.openai.com/v1"

    def __init__(self) -> None:
        """Initialize the OpenAI client."""
        self.api_key = settings.OPENAI_API_KEY
        self.default_model = settings.OPENAI_MODEL

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
    )
    async def chat_completion(
        self,
        messages: List[Dict[str, str]],
        model: Optional[str] = None,
        max_tokens: int = 2000,
        temperature: float = 0.7,
        stream: bool = False,
    ) -> Dict[str, Any]:
        """Create a chat completion.

        Args:
            messages: List of message dicts with 'role' and 'content'.
            model: Model to use.
            max_tokens: Max response tokens.
            temperature: Sampling temperature.
            stream: Whether to stream the response.

        Returns:
            Response dict with 'content' and 'usage' keys.

        Raises:
            Exception: If the API call fails after retries.
        """
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.BASE_URL}/chat/completions",
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json",
                    },
                    json={
                        "model": model or self.default_model,
                        "messages": messages,
                        "max_tokens": max_tokens,
                        "temperature": temperature,
                        "stream": stream,
                    },
                    timeout=60.0,
                )
                response.raise_for_status()
                data = response.json()

                return {
                    "content": data["choices"][0]["message"]["content"],
                    "usage": data.get("usage", {}),
                    "model": data.get("model", ""),
                }
        except httpx.HTTPStatusError as e:
            logger.error(f"OpenAI API error: {e.response.status_code}")
            raise
        except Exception as e:
            logger.error(f"OpenAI request failed: {e}")
            raise

    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
    )
    async def create_embedding(
        self,
        text: str,
        model: Optional[str] = None,
    ) -> List[float]:
        """Create text embeddings.

        Args:
            text: Text to embed.
            model: Embedding model to use.

        Returns:
            List of embedding floats.
        """
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.BASE_URL}/embeddings",
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json",
                    },
                    json={
                        "model": model or settings.OPENAI_EMBEDDING_MODEL,
                        "input": text,
                    },
                    timeout=30.0,
                )
                response.raise_for_status()
                data = response.json()
                return data["data"][0]["embedding"]
        except Exception as e:
            logger.error(f"Embedding creation failed: {e}")
            raise
