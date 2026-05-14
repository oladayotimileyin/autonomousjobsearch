"""AI service abstraction layer for OpenAI and Anthropic Claude."""

import logging
from typing import Any, Dict, List, Optional

from app.core.config import settings

logger = logging.getLogger(__name__)


class AIService:
    """Abstraction layer for AI providers with retry and fallback logic."""

    def __init__(self) -> None:
        """Initialize the AI service with configured providers."""
        self.openai_api_key = settings.OPENAI_API_KEY
        self.anthropic_api_key = settings.ANTHROPIC_API_KEY
        self.default_model = settings.OPENAI_MODEL
        self.fallback_model = settings.ANTHROPIC_MODEL
        self._token_usage: Dict[str, int] = {"prompt": 0, "completion": 0}
        self._cost_tracking: float = 0.0

    async def generate_text(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        model: Optional[str] = None,
        max_tokens: int = 2000,
        temperature: float = 0.7,
    ) -> str:
        """Generate text using the configured AI provider.

        Args:
            prompt: User prompt.
            system_prompt: Optional system prompt for context.
            model: Model to use. Defaults to configured model.
            max_tokens: Maximum tokens in response.
            temperature: Sampling temperature.

        Returns:
            Generated text response.

        Raises:
            ExternalServiceError: If all providers fail.
        """
        try:
            result = await self._call_openai(
                prompt=prompt,
                system_prompt=system_prompt,
                model=model or self.default_model,
                max_tokens=max_tokens,
                temperature=temperature,
            )
            return result
        except Exception as e:
            logger.warning(f"OpenAI call failed, falling back to Claude: {e}")
            try:
                result = await self._call_claude(
                    prompt=prompt,
                    system_prompt=system_prompt,
                    model=self.fallback_model,
                    max_tokens=max_tokens,
                    temperature=temperature,
                )
                return result
            except Exception as fallback_error:
                logger.error(f"All AI providers failed: {fallback_error}")
                raise

    async def generate_embedding(
        self,
        text: str,
        model: Optional[str] = None,
    ) -> List[float]:
        """Generate text embeddings for semantic search.

        Args:
            text: Text to embed.
            model: Embedding model to use.

        Returns:
            List of embedding floats.
        """
        try:
            return await self._get_embedding(
                text=text,
                model=model or settings.OPENAI_EMBEDDING_MODEL,
            )
        except Exception as e:
            logger.error(f"Embedding generation failed: {e}")
            raise

    async def chat_completion(
        self,
        messages: List[Dict[str, str]],
        model: Optional[str] = None,
        max_tokens: int = 2000,
        temperature: float = 0.7,
    ) -> str:
        """Multi-turn chat completion.

        Args:
            messages: List of message dicts with 'role' and 'content'.
            model: Model to use.
            max_tokens: Maximum tokens in response.
            temperature: Sampling temperature.

        Returns:
            Assistant's response text.
        """
        try:
            return await self._chat_openai(
                messages=messages,
                model=model or self.default_model,
                max_tokens=max_tokens,
                temperature=temperature,
            )
        except Exception as e:
            logger.warning(f"OpenAI chat failed, falling back: {e}")
            return await self._chat_claude(
                messages=messages,
                model=self.fallback_model,
                max_tokens=max_tokens,
                temperature=temperature,
            )

    def get_token_usage(self) -> Dict[str, int]:
        """Get cumulative token usage.

        Returns:
            Dictionary with prompt and completion token counts.
        """
        return self._token_usage.copy()

    def get_cost_estimate(self) -> float:
        """Get estimated cost of API usage.

        Returns:
            Estimated cost in USD.
        """
        return self._cost_tracking

    async def _call_openai(
        self,
        prompt: str,
        system_prompt: Optional[str],
        model: str,
        max_tokens: int,
        temperature: float,
    ) -> str:
        """Make an OpenAI API call.

        Args:
            prompt: User prompt.
            system_prompt: System prompt.
            model: Model name.
            max_tokens: Max response tokens.
            temperature: Sampling temperature.

        Returns:
            Generated text.
        """
        from app.services.integrations.openai_client import OpenAIClient

        client = OpenAIClient()
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        response = await client.chat_completion(
            messages=messages,
            model=model,
            max_tokens=max_tokens,
            temperature=temperature,
        )
        self._track_usage(response.get("usage", {}))
        return response.get("content", "")

    async def _call_claude(
        self,
        prompt: str,
        system_prompt: Optional[str],
        model: str,
        max_tokens: int,
        temperature: float,
    ) -> str:
        """Make an Anthropic Claude API call.

        Args:
            prompt: User prompt.
            system_prompt: System prompt.
            model: Model name.
            max_tokens: Max response tokens.
            temperature: Sampling temperature.

        Returns:
            Generated text.
        """
        from app.services.integrations.claude_client import ClaudeClient

        client = ClaudeClient()
        response = await client.create_message(
            prompt=prompt,
            system_prompt=system_prompt,
            model=model,
            max_tokens=max_tokens,
            temperature=temperature,
        )
        self._track_usage(response.get("usage", {}))
        return response.get("content", "")

    async def _get_embedding(self, text: str, model: str) -> List[float]:
        """Get embeddings from OpenAI.

        Args:
            text: Text to embed.
            model: Embedding model.

        Returns:
            Embedding vector.
        """
        from app.services.integrations.openai_client import OpenAIClient

        client = OpenAIClient()
        return await client.create_embedding(text=text, model=model)

    async def _chat_openai(
        self,
        messages: List[Dict[str, str]],
        model: str,
        max_tokens: int,
        temperature: float,
    ) -> str:
        """OpenAI chat completion.

        Args:
            messages: Chat messages.
            model: Model name.
            max_tokens: Max tokens.
            temperature: Temperature.

        Returns:
            Response text.
        """
        from app.services.integrations.openai_client import OpenAIClient

        client = OpenAIClient()
        response = await client.chat_completion(
            messages=messages,
            model=model,
            max_tokens=max_tokens,
            temperature=temperature,
        )
        self._track_usage(response.get("usage", {}))
        return response.get("content", "")

    async def _chat_claude(
        self,
        messages: List[Dict[str, str]],
        model: str,
        max_tokens: int,
        temperature: float,
    ) -> str:
        """Claude chat completion.

        Args:
            messages: Chat messages.
            model: Model name.
            max_tokens: Max tokens.
            temperature: Temperature.

        Returns:
            Response text.
        """
        from app.services.integrations.claude_client import ClaudeClient

        client = ClaudeClient()
        # Convert messages to Claude format
        user_messages = [m["content"] for m in messages if m["role"] == "user"]
        system_messages = [m["content"] for m in messages if m["role"] == "system"]
        prompt = "\n".join(user_messages)
        system_prompt = "\n".join(system_messages) if system_messages else None

        response = await client.create_message(
            prompt=prompt,
            system_prompt=system_prompt,
            model=model,
            max_tokens=max_tokens,
            temperature=temperature,
        )
        self._track_usage(response.get("usage", {}))
        return response.get("content", "")

    def _track_usage(self, usage: Dict[str, Any]) -> None:
        """Track token usage and costs.

        Args:
            usage: Usage data from API response.
        """
        prompt_tokens = usage.get("prompt_tokens", 0) or usage.get("input_tokens", 0)
        completion_tokens = usage.get("completion_tokens", 0) or usage.get(
            "output_tokens", 0
        )
        self._token_usage["prompt"] += prompt_tokens
        self._token_usage["completion"] += completion_tokens
        # Approximate cost calculation
        self._cost_tracking += (prompt_tokens * 0.00001) + (
            completion_tokens * 0.00003
        )
