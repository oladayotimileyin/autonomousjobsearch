"""Resume generation service with AI-powered content creation."""

import logging
from typing import Any, Dict, List, Optional

from app.services.ai_service import AIService

logger = logging.getLogger(__name__)


class ResumeGenerator:
    """AI-powered resume generation and optimization service."""

    def __init__(self) -> None:
        """Initialize the resume generator."""
        self.ai_service = AIService()

    async def generate_resume(
        self,
        user_profile: Dict[str, Any],
        target_role: str,
        template: str = "professional",
        tone: str = "professional",
    ) -> Dict[str, Any]:
        """Generate a complete resume based on user profile and target role.

        Args:
            user_profile: User profile with experience, skills, education.
            target_role: Target job role.
            template: Resume template to use.
            tone: Writing tone.

        Returns:
            Generated resume content structured by sections.
        """
        from app.prompts.resume_generation import RESUME_GENERATION_PROMPT

        prompt = RESUME_GENERATION_PROMPT.format(
            user_profile=str(user_profile),
            target_role=target_role,
            tone=tone,
        )

        try:
            content = await self.ai_service.generate_text(
                prompt=prompt,
                system_prompt="You are an expert resume writer.",
                max_tokens=3000,
            )
            return {
                "content": content,
                "template": template,
                "target_role": target_role,
                "sections": self._parse_resume_sections(content),
            }
        except Exception as e:
            logger.error(f"Resume generation failed: {e}")
            raise

    async def optimize_for_ats(
        self,
        resume_content: str,
        job_description: str,
        target_keywords: Optional[List[str]] = None,
    ) -> Dict[str, Any]:
        """Optimize resume for ATS (Applicant Tracking System) compatibility.

        Args:
            resume_content: Current resume content.
            job_description: Target job description.
            target_keywords: Keywords to optimize for.

        Returns:
            Optimized resume with ATS score.
        """
        from app.prompts.resume_generation import ATS_OPTIMIZATION_PROMPT

        prompt = ATS_OPTIMIZATION_PROMPT.format(
            resume_content=resume_content,
            job_description=job_description,
            keywords=", ".join(target_keywords or []),
        )

        try:
            optimized = await self.ai_service.generate_text(
                prompt=prompt,
                system_prompt="You are an ATS optimization expert.",
                max_tokens=3000,
            )
            score = self._calculate_ats_score(optimized, job_description)
            return {
                "content": optimized,
                "ats_score": score,
                "keywords_matched": target_keywords or [],
            }
        except Exception as e:
            logger.error(f"ATS optimization failed: {e}")
            raise

    async def tailor_to_job(
        self,
        resume_content: str,
        job_description: str,
        company_info: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Tailor a resume specifically for a job posting.

        Args:
            resume_content: Current resume content.
            job_description: Job description to tailor for.
            company_info: Optional company context.

        Returns:
            Tailored resume content.
        """
        prompt = (
            f"Tailor this resume for the following job:\n\n"
            f"Resume:\n{resume_content}\n\n"
            f"Job Description:\n{job_description}\n\n"
        )
        if company_info:
            prompt += f"Company Info:\n{company_info}\n\n"

        prompt += "Adjust the resume to highlight relevant experience and skills."

        try:
            tailored = await self.ai_service.generate_text(
                prompt=prompt,
                max_tokens=3000,
            )
            return {"content": tailored, "tailored_for": job_description[:100]}
        except Exception as e:
            logger.error(f"Resume tailoring failed: {e}")
            raise

    async def suggest_improvements(
        self,
        resume_content: str,
    ) -> List[Dict[str, str]]:
        """Suggest improvements for a resume.

        Args:
            resume_content: Current resume content.

        Returns:
            List of improvement suggestions.
        """
        prompt = (
            f"Review this resume and provide specific improvement suggestions:\n\n"
            f"{resume_content}\n\n"
            f"Provide suggestions as a structured list."
        )

        try:
            response = await self.ai_service.generate_text(
                prompt=prompt,
                max_tokens=1500,
            )
            return [{"suggestion": response}]
        except Exception as e:
            logger.error(f"Improvement suggestions failed: {e}")
            return []

    async def export_pdf(self, resume_content: Dict[str, Any]) -> bytes:
        """Export resume as PDF.

        Args:
            resume_content: Structured resume content.

        Returns:
            PDF file bytes.
        """
        from app.utils.pdf_generator import generate_pdf

        return await generate_pdf(resume_content)

    async def export_docx(self, resume_content: Dict[str, Any]) -> bytes:
        """Export resume as DOCX.

        Args:
            resume_content: Structured resume content.

        Returns:
            DOCX file bytes.
        """
        from app.utils.docx_generator import generate_docx

        return await generate_docx(resume_content)

    def _parse_resume_sections(self, content: str) -> Dict[str, str]:
        """Parse resume content into sections.

        Args:
            content: Raw resume text.

        Returns:
            Dictionary of section name to section content.
        """
        sections = {
            "summary": "",
            "experience": "",
            "skills": "",
            "education": "",
        }
        # Basic section parsing logic
        current_section = "summary"
        for line in content.split("\n"):
            lower_line = line.lower().strip()
            if "experience" in lower_line:
                current_section = "experience"
            elif "skill" in lower_line:
                current_section = "skills"
            elif "education" in lower_line:
                current_section = "education"
            else:
                sections[current_section] += line + "\n"
        return sections

    def _calculate_ats_score(self, resume: str, job_description: str) -> int:
        """Calculate an ATS compatibility score.

        Args:
            resume: Resume text.
            job_description: Job description text.

        Returns:
            ATS score from 0-100.
        """
        # Simple keyword overlap scoring
        resume_words = set(resume.lower().split())
        job_words = set(job_description.lower().split())
        common = resume_words & job_words
        if job_words:
            return min(100, int(len(common) / len(job_words) * 100))
        return 50
