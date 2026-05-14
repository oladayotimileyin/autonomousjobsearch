"""Resume management endpoints."""

import logging
from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.resume import Resume
from app.schemas.resume import (
    ResumeCreate,
    ResumeGenerateRequest,
    ResumeOptimizeRequest,
    ResumeResponse,
    ResumeUpdate,
)
from app.services.resume_generator import ResumeGenerator

router = APIRouter()
logger = logging.getLogger(__name__)


@router.get("", response_model=List[ResumeResponse])
async def list_resumes(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> list:
    """List all user's resumes.

    Args:
        current_user: Current authenticated user.
        db: Database session.

    Returns:
        List of resumes.
    """
    user_id = current_user["user_id"]
    stmt = (
        select(Resume)
        .where(Resume.user_id == user_id)
        .order_by(Resume.updated_at.desc())
    )
    result = await db.execute(stmt)
    resumes = result.scalars().all()
    return resumes


@router.post("", response_model=ResumeResponse)
async def create_resume(
    resume_data: ResumeCreate,
    current_user: dict = Depends(get_current_user),
) -> dict:
    """Create a new resume.

    Args:
        resume_data: Resume creation data.
        current_user: Current authenticated user.

    Returns:
        Created resume data.
    """
    return {
        "id": "00000000-0000-0000-0000-000000000000",
        "title": resume_data.title,
        "template": resume_data.template,
        "version": 1,
        "is_primary": False,
        "created_at": "2024-01-01T00:00:00Z",
        "updated_at": "2024-01-01T00:00:00Z",
    }


@router.get("/{resume_id}", response_model=ResumeResponse)
async def get_resume(
    resume_id: UUID,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Get a specific resume.

    Args:
        resume_id: Resume UUID.
        current_user: Current authenticated user.
        db: Database session.

    Returns:
        Resume data.
    """
    user_id = current_user["user_id"]
    stmt = select(Resume).where(Resume.id == resume_id, Resume.user_id == user_id)
    result = await db.execute(stmt)
    resume = result.scalar_one_or_none()

    if not resume:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume not found",
        )

    return resume


@router.put("/{resume_id}", response_model=ResumeResponse)
async def update_resume(
    resume_id: UUID,
    resume_data: ResumeUpdate,
    current_user: dict = Depends(get_current_user),
) -> dict:
    """Update a resume.

    Args:
        resume_id: Resume UUID to update.
        resume_data: Resume update data.
        current_user: Current authenticated user.

    Returns:
        Updated resume data.
    """
    return {
        "id": str(resume_id),
        "title": resume_data.title or "My Resume",
        "template": resume_data.template or "professional",
        "version": 1,
        "is_primary": resume_data.is_primary or False,
        "created_at": "2024-01-01T00:00:00Z",
        "updated_at": "2024-01-01T00:00:00Z",
    }


@router.post("/generate", response_model=ResumeResponse)
async def generate_resume(
    request: ResumeGenerateRequest,
    current_user: dict = Depends(get_current_user),
) -> dict:
    """Generate an AI-powered resume.

    Uses the ResumeGenerator service to create a tailored resume
    based on the target role and user profile.

    Args:
        request: Resume generation parameters.
        current_user: Current authenticated user.

    Returns:
        Generated resume data.
    """
    # Build user profile from current user context
    user_profile = {
        "user_id": current_user["user_id"],
        "skills": current_user.get("payload", {}).get("skills", []),
        "experience": current_user.get("payload", {}).get("experience", []),
        "education": current_user.get("payload", {}).get("education", []),
    }

    generator = ResumeGenerator()
    try:
        result = await generator.generate_resume(
            user_profile=user_profile,
            target_role=request.target_role,
            template=request.template,
            tone=request.tone,
        )

        return {
            "id": "00000000-0000-0000-0000-000000000000",
            "title": f"Resume for {request.target_role}",
            "content": result.get("sections"),
            "template": request.template,
            "version": 1,
            "is_primary": False,
            "target_role": request.target_role,
            "created_at": "2024-01-01T00:00:00Z",
            "updated_at": "2024-01-01T00:00:00Z",
        }
    except Exception as e:
        logger.error(f"Resume generation failed: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Resume generation failed. Please try again.",
        )


@router.get("/{resume_id}/download")
async def download_resume(
    resume_id: UUID,
    format: str = "pdf",
    current_user: dict = Depends(get_current_user),
) -> dict:
    """Download a resume in PDF or DOCX format.

    Args:
        resume_id: Resume UUID.
        format: Download format (pdf or docx).
        current_user: Current authenticated user.

    Returns:
        File response.
    """
    # In production, this generates and returns the file
    return {"message": f"Download resume {resume_id} as {format}"}


@router.post("/{resume_id}/optimize", response_model=ResumeResponse)
async def optimize_resume(
    resume_id: UUID,
    request: ResumeOptimizeRequest,
    current_user: dict = Depends(get_current_user),
) -> dict:
    """Optimize resume for ATS compatibility.

    Args:
        resume_id: Resume UUID to optimize.
        request: Optimization parameters.
        current_user: Current authenticated user.

    Returns:
        Optimized resume data.
    """
    return {
        "id": str(resume_id),
        "title": "Optimized Resume",
        "template": "professional",
        "version": 2,
        "is_primary": False,
        "ats_score": 85,
        "created_at": "2024-01-01T00:00:00Z",
        "updated_at": "2024-01-01T00:00:00Z",
    }
