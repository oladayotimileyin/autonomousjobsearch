"""Cover letter schemas."""

import uuid
from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class CoverLetterCreate(BaseModel):
    """Schema for creating a cover letter."""

    title: str
    job_id: Optional[uuid.UUID] = None
    content: Optional[str] = None
    tone: str = "professional"
    target_company: Optional[str] = None
    target_role: Optional[str] = None


class CoverLetterGenerateRequest(BaseModel):
    """Schema for AI cover letter generation."""

    job_id: Optional[uuid.UUID] = None
    job_description: Optional[str] = None
    company_name: str
    role_title: str
    tone: str = "professional"
    key_points: Optional[list] = None
    resume_id: Optional[uuid.UUID] = None


class CoverLetterResponse(BaseModel):
    """Schema for cover letter response."""

    id: uuid.UUID
    title: str
    content: Optional[str] = None
    tone: str
    version: int
    target_company: Optional[str] = None
    target_role: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        """Pydantic config."""

        from_attributes = True


class CoverLetterUpdate(BaseModel):
    """Schema for updating a cover letter."""

    title: Optional[str] = None
    content: Optional[str] = None
    tone: Optional[str] = None
