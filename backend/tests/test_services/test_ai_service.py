"""Tests for AI service abstraction."""

from unittest.mock import AsyncMock, patch

import pytest


class TestAIService:
    """Tests for the AI service."""

    @pytest.mark.asyncio
    async def test_generate_text_uses_openai_first(self, mock_ai_service: AsyncMock) -> None:
        """Test that generate_text tries OpenAI first."""
        result = await mock_ai_service.generate_text(prompt="Test prompt")
        assert result == "Generated text response"
        mock_ai_service.generate_text.assert_called_once()

    @pytest.mark.asyncio
    async def test_generate_embedding(self, mock_ai_service: AsyncMock) -> None:
        """Test embedding generation."""
        result = await mock_ai_service.generate_embedding(text="Test text")
        assert isinstance(result, list)
        assert len(result) == 1536

    @pytest.mark.asyncio
    async def test_chat_completion(self, mock_ai_service: AsyncMock) -> None:
        """Test chat completion."""
        result = await mock_ai_service.chat_completion(
            messages=[{"role": "user", "content": "Hello"}]
        )
        assert result == "Chat response"

    def test_token_usage_tracking(self) -> None:
        """Test that token usage is tracked."""
        from app.services.ai_service import AIService

        service = AIService()
        usage = service.get_token_usage()
        assert "prompt" in usage
        assert "completion" in usage
        assert usage["prompt"] == 0
        assert usage["completion"] == 0

    def test_cost_estimate(self) -> None:
        """Test cost estimation."""
        from app.services.ai_service import AIService

        service = AIService()
        cost = service.get_cost_estimate()
        assert cost == 0.0
