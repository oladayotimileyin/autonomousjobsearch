"""Email generation service for cold outreach and follow-ups."""

import logging
from typing import Any, Dict, List, Optional

from app.services.ai_service import AIService

logger = logging.getLogger(__name__)


class EmailGenerator:
    """AI-powered email generation for outreach campaigns."""

    def __init__(self) -> None:
        """Initialize the email generator."""
        self.ai_service = AIService()

    async def generate_cold_email(
        self,
        sender_profile: Dict[str, Any],
        lead_info: Dict[str, Any],
        context: Optional[str] = None,
        tone: str = "professional",
    ) -> Dict[str, str]:
        """Generate a personalized cold outreach email.

        Args:
            sender_profile: Sender's profile information.
            lead_info: Recipient lead information.
            context: Additional context for personalization.
            tone: Email tone.

        Returns:
            Dict with 'subject' and 'body' keys.
        """
        from app.prompts.cold_email import COLD_EMAIL_PROMPT

        prompt = COLD_EMAIL_PROMPT.format(
            sender_name=sender_profile.get("name", ""),
            sender_role=sender_profile.get("role", ""),
            recipient_name=lead_info.get("name", ""),
            recipient_title=lead_info.get("title", ""),
            recipient_company=lead_info.get("company", ""),
            context=context or "",
            tone=tone,
        )

        try:
            response = await self.ai_service.generate_text(
                prompt=prompt,
                system_prompt="You are an expert at writing concise, compelling cold emails.",
                max_tokens=800,
                temperature=0.8,
            )
            return self._parse_email_response(response)
        except Exception as e:
            logger.error(f"Cold email generation failed: {e}")
            raise

    async def generate_followup(
        self,
        previous_email: str,
        lead_info: Dict[str, Any],
        followup_number: int = 1,
    ) -> Dict[str, str]:
        """Generate a follow-up email.

        Args:
            previous_email: Content of the previous email.
            lead_info: Recipient information.
            followup_number: Which follow-up this is (1, 2, 3, etc.).

        Returns:
            Dict with 'subject' and 'body' keys.
        """
        from app.prompts.cold_email import FOLLOWUP_PROMPT

        prompt = FOLLOWUP_PROMPT.format(
            previous_email=previous_email,
            recipient_name=lead_info.get("name", ""),
            followup_number=followup_number,
        )

        try:
            response = await self.ai_service.generate_text(
                prompt=prompt,
                max_tokens=600,
                temperature=0.7,
            )
            return self._parse_email_response(response)
        except Exception as e:
            logger.error(f"Follow-up generation failed: {e}")
            raise

    async def generate_sequence(
        self,
        sender_profile: Dict[str, Any],
        lead_info: Dict[str, Any],
        num_steps: int = 3,
    ) -> List[Dict[str, str]]:
        """Generate a complete email sequence.

        Args:
            sender_profile: Sender information.
            lead_info: Recipient information.
            num_steps: Number of emails in the sequence.

        Returns:
            List of email dicts with 'subject' and 'body'.
        """
        sequence: List[Dict[str, str]] = []

        # Generate initial cold email
        initial = await self.generate_cold_email(sender_profile, lead_info)
        sequence.append(initial)

        # Generate follow-ups
        previous = initial["body"]
        for i in range(1, num_steps):
            followup = await self.generate_followup(
                previous_email=previous,
                lead_info=lead_info,
                followup_number=i,
            )
            sequence.append(followup)
            previous = followup["body"]

        return sequence

    async def personalize_template(
        self,
        template: str,
        lead_info: Dict[str, Any],
        variables: Optional[Dict[str, str]] = None,
    ) -> str:
        """Personalize an email template with lead-specific data.

        Args:
            template: Email template with placeholders.
            lead_info: Lead information for personalization.
            variables: Additional template variables.

        Returns:
            Personalized email text.
        """
        # Replace basic template variables
        personalized = template
        personalized = personalized.replace("{{name}}", lead_info.get("name", ""))
        personalized = personalized.replace("{{company}}", lead_info.get("company", ""))
        personalized = personalized.replace("{{title}}", lead_info.get("title", ""))

        if variables:
            for key, value in variables.items():
                personalized = personalized.replace(f"{{{{{key}}}}}", value)

        return personalized

    def _parse_email_response(self, response: str) -> Dict[str, str]:
        """Parse AI response into subject and body.

        Args:
            response: Raw AI response text.

        Returns:
            Dict with 'subject' and 'body' keys.
        """
        lines = response.strip().split("\n")
        subject = ""
        body_lines = []

        for i, line in enumerate(lines):
            if line.lower().startswith("subject:"):
                subject = line[8:].strip()
            elif subject:
                body_lines.append(line)

        if not subject and lines:
            subject = lines[0][:100]
            body_lines = lines[1:]

        return {
            "subject": subject,
            "body": "\n".join(body_lines).strip(),
        }
