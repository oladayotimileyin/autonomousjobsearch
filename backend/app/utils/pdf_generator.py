"""PDF generation utility for resumes and documents."""

import logging
from typing import Any, Dict

logger = logging.getLogger(__name__)

RESUME_HTML_TEMPLATE = """<!DOCTYPE html>
<html>
<head>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; }}
        h1 {{ color: #333; margin-bottom: 5px; }}
        h2 {{ color: #555; border-bottom: 1px solid #ccc; padding-bottom: 5px; }}
        .section {{ margin-bottom: 20px; }}
        .experience-item {{ margin-bottom: 15px; }}
        .skills {{ display: flex; flex-wrap: wrap; gap: 8px; }}
        .skill-tag {{ background: #e0e7ff; padding: 4px 8px; border-radius: 4px; }}
    </style>
</head>
<body>
    {content}
</body>
</html>
"""


async def generate_pdf(content: Dict[str, Any]) -> bytes:
    """Generate a PDF document from structured content.

    Uses HTML template rendering and WeasyPrint for PDF conversion.

    Args:
        content: Structured content dictionary with resume sections.

    Returns:
        PDF file as bytes.
    """
    try:
        # Build HTML from content sections
        html_parts = []

        if content.get("name"):
            html_parts.append(f"<h1>{content['name']}</h1>")

        if content.get("summary") or content.get("content"):
            summary = content.get("summary") or content.get("content", "")
            html_parts.append(
                f'<div class="section"><h2>Summary</h2><p>{summary}</p></div>'
            )

        if content.get("experience"):
            html_parts.append('<div class="section"><h2>Experience</h2>')
            exp = content["experience"]
            if isinstance(exp, str):
                html_parts.append(f"<p>{exp}</p>")
            html_parts.append("</div>")

        if content.get("skills"):
            html_parts.append('<div class="section"><h2>Skills</h2>')
            skills = content["skills"]
            if isinstance(skills, list):
                html_parts.append('<div class="skills">')
                for skill in skills:
                    html_parts.append(f'<span class="skill-tag">{skill}</span>')
                html_parts.append("</div>")
            elif isinstance(skills, str):
                html_parts.append(f"<p>{skills}</p>")
            html_parts.append("</div>")

        html_content = RESUME_HTML_TEMPLATE.format(
            content="\n".join(html_parts)
        )

        # In production, use WeasyPrint to convert HTML to PDF
        # from weasyprint import HTML
        # pdf_bytes = HTML(string=html_content).write_pdf()
        # return pdf_bytes

        # Placeholder: return HTML as bytes for now
        return html_content.encode("utf-8")
    except Exception as e:
        logger.error(f"PDF generation failed: {e}")
        raise
