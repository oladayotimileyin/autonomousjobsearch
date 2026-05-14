"""Cover letter generation service."""

import logging
from typing import Any, Dict, Optional

from app.services.ai_service import AIService

logger = logging.getLogger(__name__)


class CoverLetterGenerator:
    """AI-powered cover letter generation and personalization."""

    def __init__(self) -> None:
        """Initialize the cover letter generator."""
        self.ai_service = AIService()

    async def generate(
        self,
        user_profile: Dict[str, Any],
        job_description: str,
        company_name: str,
        role_title: str,
        tone: str = "professional",
    ) -> str:
        """Generate a personalized cover letter.

        Args:
            user_profile: User profile data.
            job_description: Target job description.
            company_name: Company name.
            role_title: Role title.
            tone: Writing tone (professional, casual, enthusiastic).

        Returns:
            Generated cover letter text.
        """
        from app.prompts.cover_letter import COVER_LETTER_PROMPT

        prompt = COVER_LETTER_PROMPT.format(
            user_profile=str(user_profile),
            job_description=job_description,
            company_name=company_name,
            role_title=role_title,
            tone=tone,
        )

        try:
            content = await self.ai_service.generate_text(
                prompt=prompt,
                system_prompt="You are an expert cover letter writer.",
                max_tokens=1500,
                temperature=0.8,
            )
            return content
        except Exception as e:
            logger.error(f"Cover letter generation failed: {e}")
            raise

    async def personalize(
        self,
        template: str,
        lead_info: Dict[str, Any],
        company_info: Optional[Dict[str, Any]] = None,
    ) -> str:
        """Personalize a cover letter template for a specific recipient.

        Args:
            template: Cover letter template text.
            lead_info: Information about the recipient.
            company_info: Company context.

        Returns:
            Personalized cover letter.
        """
        prompt = (
            f"Personalize this cover letter template:\n\n{template}\n\n"
            f"Recipient: {lead_info.get('name', 'Hiring Manager')}\n"
            f"Title: {lead_info.get('title', '')}\n"
            f"Company: {lead_info.get('company', '')}\n"
        )
        if company_info:
            prompt += f"\nCompany context: {str(company_info)}"

        try:
            return await self.ai_service.generate_text(
                prompt=prompt,
                max_tokens=1500,
            )
        except Exception as e:
            logger.error(f"Cover letter personalization failed: {e}")
            raise

    async def adjust_tone(self, content: str, target_tone: str) -> str:
        """Adjust the tone of a cover letter.

        Args:
            content: Original cover letter content.
            target_tone: Target tone (professional, casual, enthusiastic).

        Returns:
            Cover letter with adjusted tone.
        """
        prompt = (
            f"Rewrite this cover letter in a {target_tone} tone:\n\n{content}"
        )
        try:
            return await self.ai_service.generate_text(
                prompt=prompt,
                max_tokens=1500,
            )
        except Exception as e:
            logger.error(f"Tone adjustment failed: {e}")
            raise

    async def get_company_context(self, company_name: str) -> Dict[str, Any]:
        """Get company context for personalization.

        Args:
            company_name: Name of the company.

        Returns:
            Company context data.
        """
        # In production, this would query company databases or scrape info
        return {
            "name": company_name,
            "industry": "Technology",
            "values": [],
            "recent_news": [],
        }
