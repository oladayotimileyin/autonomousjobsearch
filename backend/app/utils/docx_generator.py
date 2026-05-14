"""DOCX generation utility for Word format resumes."""

import logging
from typing import Any, Dict

logger = logging.getLogger(__name__)


async def generate_docx(content: Dict[str, Any]) -> bytes:
    """Generate a DOCX document from structured content.

    Uses python-docx for Word document generation.

    Args:
        content: Structured content dictionary with resume sections.

    Returns:
        DOCX file as bytes.
    """
    try:
        # In production, use python-docx:
        # from docx import Document
        # from io import BytesIO
        #
        # doc = Document()
        # doc.add_heading(content.get("name", "Resume"), 0)
        #
        # if content.get("summary"):
        #     doc.add_heading("Summary", level=1)
        #     doc.add_paragraph(content["summary"])
        #
        # if content.get("experience"):
        #     doc.add_heading("Experience", level=1)
        #     doc.add_paragraph(content["experience"])
        #
        # if content.get("skills"):
        #     doc.add_heading("Skills", level=1)
        #     skills = content["skills"]
        #     if isinstance(skills, list):
        #         doc.add_paragraph(", ".join(skills))
        #     else:
        #         doc.add_paragraph(str(skills))
        #
        # buffer = BytesIO()
        # doc.save(buffer)
        # return buffer.getvalue()

        # Placeholder implementation
        text_content = f"Resume: {content.get('name', 'Untitled')}\n\n"
        if content.get("summary") or content.get("content"):
            text_content += f"Summary:\n{content.get('summary') or content.get('content', '')}\n\n"
        if content.get("experience"):
            text_content += f"Experience:\n{content['experience']}\n\n"
        if content.get("skills"):
            skills = content["skills"]
            if isinstance(skills, list):
                text_content += f"Skills: {', '.join(skills)}\n"
            else:
                text_content += f"Skills: {skills}\n"

        return text_content.encode("utf-8")
    except Exception as e:
        logger.error(f"DOCX generation failed: {e}")
        raise
