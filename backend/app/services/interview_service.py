"""Interview preparation service."""

import logging
from typing import Any, Dict, List, Optional

from app.services.ai_service import AIService

logger = logging.getLogger(__name__)


class InterviewService:
    """AI-powered interview preparation and mock interview service."""

    def __init__(self) -> None:
        """Initialize the interview service."""
        self.ai_service = AIService()

    async def generate_questions(
        self,
        role: str,
        company: Optional[str] = None,
        interview_type: str = "behavioral",
        num_questions: int = 10,
        difficulty: str = "medium",
    ) -> List[Dict[str, Any]]:
        """Generate interview questions for a specific role.

        Args:
            role: Target job role.
            company: Company name for context.
            interview_type: Type of interview (behavioral, technical, system design).
            num_questions: Number of questions to generate.
            difficulty: Difficulty level.

        Returns:
            List of generated questions with tips.
        """
        from app.prompts.interview_prep import INTERVIEW_QUESTIONS_PROMPT

        prompt = INTERVIEW_QUESTIONS_PROMPT.format(
            role=role,
            company=company or "a technology company",
            interview_type=interview_type,
            num_questions=num_questions,
            difficulty=difficulty,
        )

        try:
            response = await self.ai_service.generate_text(
                prompt=prompt,
                system_prompt="You are an expert interview coach.",
                max_tokens=2000,
            )
            return [{"question": q.strip(), "type": interview_type}
                    for q in response.split("\n") if q.strip()]
        except Exception as e:
            logger.error(f"Question generation failed: {e}")
            return []

    async def prepare_star_responses(
        self,
        questions: List[str],
        user_experience: Dict[str, Any],
    ) -> List[Dict[str, Any]]:
        """Prepare STAR-format responses for behavioral questions.

        Args:
            questions: List of interview questions.
            user_experience: User's work experience data.

        Returns:
            List of STAR-format response suggestions.
        """
        responses = []
        for question in questions:
            prompt = (
                f"Create a STAR response for this interview question based on "
                f"the candidate's experience:\n\n"
                f"Question: {question}\n"
                f"Experience: {str(user_experience)}\n\n"
                f"Format as: Situation, Task, Action, Result"
            )
            try:
                response = await self.ai_service.generate_text(
                    prompt=prompt,
                    max_tokens=500,
                )
                responses.append({
                    "question": question,
                    "star_response": response,
                })
            except Exception as e:
                logger.error(f"STAR response generation failed: {e}")
                responses.append({
                    "question": question,
                    "star_response": "Unable to generate response.",
                })
        return responses

    async def mock_interview(
        self,
        role: str,
        company: Optional[str] = None,
        interview_type: str = "behavioral",
        num_questions: int = 5,
    ) -> Dict[str, Any]:
        """Conduct a mock interview session.

        Args:
            role: Target role.
            company: Company name.
            interview_type: Type of interview.
            num_questions: Number of questions.

        Returns:
            Mock interview session data.
        """
        questions = await self.generate_questions(
            role=role,
            company=company,
            interview_type=interview_type,
            num_questions=num_questions,
        )

        return {
            "role": role,
            "company": company,
            "interview_type": interview_type,
            "questions": questions,
            "tips": [
                "Use the STAR method for behavioral questions",
                "Research the company beforehand",
                "Prepare questions to ask the interviewer",
                "Practice your responses out loud",
            ],
        }

    async def salary_guidance(
        self,
        role: str,
        location: Optional[str] = None,
        experience_years: int = 0,
    ) -> Dict[str, Any]:
        """Provide salary negotiation guidance.

        Args:
            role: Target role.
            location: Location for market data.
            experience_years: Years of experience.

        Returns:
            Salary guidance and negotiation tips.
        """
        prompt = (
            f"Provide salary negotiation guidance for:\n"
            f"Role: {role}\n"
            f"Location: {location or 'Remote/US'}\n"
            f"Experience: {experience_years} years\n\n"
            f"Include salary range estimates and negotiation strategies."
        )

        try:
            guidance = await self.ai_service.generate_text(
                prompt=prompt,
                max_tokens=1000,
            )
            return {
                "role": role,
                "location": location,
                "experience_years": experience_years,
                "guidance": guidance,
            }
        except Exception as e:
            logger.error(f"Salary guidance generation failed: {e}")
            return {
                "role": role,
                "guidance": "Unable to generate guidance at this time.",
            }
