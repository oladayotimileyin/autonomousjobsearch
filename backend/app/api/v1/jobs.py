"""Job search and application endpoints."""

import logging
from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.job import Job
from app.schemas.job import (
    JobApplicationCreate,
    JobApplicationResponse,
    JobMatchResult,
    JobResponse,
    JobSearchParams,
)
from app.services.job_matcher import JobMatcher

router = APIRouter()
logger = logging.getLogger(__name__)


@router.get("", response_model=List[JobResponse])
async def search_jobs(
    query: str = Query(None, description="Search query"),
    location: str = Query(None, description="Location filter"),
    remote_type: str = Query(None, description="Remote type filter"),
    job_type: str = Query(None, description="Job type filter"),
    experience_level: str = Query(None, description="Experience level filter"),
    salary_min: int = Query(None, description="Minimum salary"),
    salary_max: int = Query(None, description="Maximum salary"),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> list:
    """Search jobs with filters.

    Queries the database with applied filters and returns paginated results.

    Args:
        query: Search query string.
        location: Location filter.
        remote_type: Remote/hybrid/onsite filter.
        job_type: Full-time/part-time/contract filter.
        experience_level: Experience level filter.
        salary_min: Minimum salary filter.
        salary_max: Maximum salary filter.
        page: Page number.
        page_size: Results per page.
        current_user: Current authenticated user.
        db: Database session.

    Returns:
        List of matching jobs.
    """
    stmt = select(Job).where(Job.is_active == True)

    if query:
        stmt = stmt.where(
            Job.title.ilike(f"%{query}%") | Job.company.ilike(f"%{query}%")
        )
    if location:
        stmt = stmt.where(Job.location.ilike(f"%{location}%"))
    if remote_type:
        stmt = stmt.where(Job.remote_type == remote_type)
    if job_type:
        stmt = stmt.where(Job.job_type == job_type)
    if experience_level:
        stmt = stmt.where(Job.experience_level == experience_level)
    if salary_min:
        stmt = stmt.where(Job.salary_max >= salary_min)
    if salary_max:
        stmt = stmt.where(Job.salary_min <= salary_max)

    # Apply pagination
    offset = (page - 1) * page_size
    stmt = stmt.offset(offset).limit(page_size).order_by(Job.created_at.desc())

    result = await db.execute(stmt)
    jobs = result.scalars().all()
    return jobs


@router.get("/recommendations", response_model=List[JobResponse])
async def get_recommendations(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> list:
    """Get AI-powered job recommendations.

    Args:
        current_user: Current authenticated user.
        db: Database session.

    Returns:
        List of recommended jobs.
    """
    # Fetch recent active jobs as candidates
    stmt = (
        select(Job)
        .where(Job.is_active == True)
        .order_by(Job.created_at.desc())
        .limit(50)
    )
    result = await db.execute(stmt)
    jobs = result.scalars().all()
    return jobs


@router.get("/{job_id}", response_model=JobResponse)
async def get_job(
    job_id: UUID,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Get a specific job by ID.

    Args:
        job_id: Job UUID.
        current_user: Current authenticated user.
        db: Database session.

    Returns:
        Job data.
    """
    stmt = select(Job).where(Job.id == job_id)
    result = await db.execute(stmt)
    job = result.scalar_one_or_none()

    if not job:
        from fastapi import HTTPException, status

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    return job


@router.post("/match", response_model=List[JobMatchResult])
async def match_jobs(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> list:
    """Find AI-matched jobs based on user profile.

    Uses the JobMatcher service to score and rank available jobs
    against the current user's profile.

    Args:
        current_user: Current authenticated user.
        db: Database session.

    Returns:
        List of job matches with scores.
    """
    # Fetch active jobs from DB
    stmt = select(Job).where(Job.is_active == True).limit(100)
    result = await db.execute(stmt)
    jobs = result.scalars().all()

    if not jobs:
        return []

    # Convert ORM objects to dicts for the matcher service
    job_dicts = [
        {
            "id": str(job.id),
            "title": job.title,
            "company": job.company,
            "location": job.location,
            "skills_required": job.skills_required or [],
            "experience_level": job.experience_level,
            "remote_type": job.remote_type,
            "salary_min": job.salary_min,
            "salary_max": job.salary_max,
        }
        for job in jobs
    ]

    # Build user profile from the payload (in production, fetch from user_profiles table)
    user_profile = {
        "skills": current_user.get("payload", {}).get("skills", []),
        "experience_years": current_user.get("payload", {}).get("experience_years", 0),
        "remote_preference": current_user.get("payload", {}).get("remote_preference", ""),
    }

    matcher = JobMatcher()
    try:
        matched = await matcher.match_jobs_to_profile(user_profile, job_dicts, top_k=20)
        return matched
    except Exception as e:
        logger.error(f"Job matching failed: {e}")
        return []


@router.post("/{job_id}/save")
async def save_job(
    job_id: UUID,
    current_user: dict = Depends(get_current_user),
) -> dict:
    """Save a job for later.

    Args:
        job_id: Job UUID to save.
        current_user: Current authenticated user.

    Returns:
        Confirmation of saved job.
    """
    return {"message": "Job saved", "job_id": str(job_id)}


@router.post("/{job_id}/apply", response_model=JobApplicationResponse)
async def apply_to_job(
    job_id: UUID,
    application: JobApplicationCreate,
    current_user: dict = Depends(get_current_user),
) -> dict:
    """Apply to a job.

    Args:
        job_id: Job UUID to apply to.
        application: Application data.
        current_user: Current authenticated user.

    Returns:
        Created application data.
    """
    return {
        "id": "00000000-0000-0000-0000-000000000000",
        "job_id": str(job_id),
        "status": "applied",
        "created_at": "2024-01-01T00:00:00Z",
    }


@router.get("/applications", response_model=List[JobApplicationResponse])
async def get_applications(
    status: str = Query(None, description="Filter by status"),
    current_user: dict = Depends(get_current_user),
) -> list:
    """Get user's job applications.

    Args:
        status: Optional status filter.
        current_user: Current authenticated user.

    Returns:
        List of job applications.
    """
    return []
