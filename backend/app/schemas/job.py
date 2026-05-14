"""Job-related schemas."""

import uuid
from datetime import date, datetime
from typing import List, Optional

from pydantic import BaseModel


class JobCreate(BaseModel):
    """Schema for creating a job listing."""

    title: str
    company: str
    location: Optional[str] = None
    description: Optional[str] = None
    requirements: Optional[str] = None
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    salary_currency: Optional[str] = "USD"
    job_type: Optional[str] = None
    remote_type: Optional[str] = None
    experience_level: Optional[str] = None
    skills_required: Optional[List[str]] = None
    source: Optional[str] = None
    source_url: Optional[str] = None
    posted_date: Optional[date] = None


class JobResponse(BaseModel):
    """Schema for job response."""

    id: uuid.UUID
    title: str
    company: str
    location: Optional[str] = None
    description: Optional[str] = None
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    salary_currency: Optional[str] = None
    job_type: Optional[str] = None
    remote_type: Optional[str] = None
    experience_level: Optional[str] = None
    skills_required: Optional[List[str]] = None
    source: Optional[str] = None
    source_url: Optional[str] = None
    posted_date: Optional[date] = None
    is_active: bool
    created_at: datetime

    class Config:
        """Pydantic config."""

        from_attributes = True


class JobSearchParams(BaseModel):
    """Schema for job search parameters."""

    query: Optional[str] = None
    location: Optional[str] = None
    remote_type: Optional[str] = None
    job_type: Optional[str] = None
    experience_level: Optional[str] = None
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    skills: Optional[List[str]] = None
    sources: Optional[List[str]] = None
    page: int = 1
    page_size: int = 20


class JobApplicationCreate(BaseModel):
    """Schema for creating a job application."""

    job_id: uuid.UUID
    status: str = "applied"
    notes: Optional[str] = None
    resume_id: Optional[uuid.UUID] = None
    cover_letter_id: Optional[uuid.UUID] = None


class JobApplicationResponse(BaseModel):
    """Schema for job application response."""

    id: uuid.UUID
    job_id: uuid.UUID
    status: str
    applied_date: Optional[datetime] = None
    notes: Optional[str] = None
    match_score: Optional[int] = None
    created_at: datetime
    job: Optional[JobResponse] = None

    class Config:
        """Pydantic config."""

        from_attributes = True


class JobMatchResult(BaseModel):
    """Schema for job matching results."""

    job: JobResponse
    match_score: float
    matching_skills: List[str] = []
    missing_skills: List[str] = []
    reasoning: Optional[str] = None
