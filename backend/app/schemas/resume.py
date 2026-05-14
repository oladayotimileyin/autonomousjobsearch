"""Resume schemas."""

import uuid
from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class ResumeCreate(BaseModel):
    """Schema for creating a resume."""

    title: str
    content: Optional[dict] = None
    raw_text: Optional[str] = None
    template: str = "professional"
    target_role: Optional[str] = None


class ResumeUpdate(BaseModel):
    """Schema for updating a resume."""

    title: Optional[str] = None
    content: Optional[dict] = None
    raw_text: Optional[str] = None
    template: Optional[str] = None
    is_primary: Optional[bool] = None
    target_role: Optional[str] = None


class ResumeResponse(BaseModel):
    """Schema for resume response."""

    id: uuid.UUID
    title: str
    content: Optional[dict] = None
    template: str
    version: int
    is_primary: bool
    target_role: Optional[str] = None
    ats_score: Optional[int] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        """Pydantic config."""

        from_attributes = True


class ResumeGenerateRequest(BaseModel):
    """Schema for AI resume generation request."""

    target_role: str
    target_company: Optional[str] = None
    job_description: Optional[str] = None
    template: str = "professional"
    tone: str = "professional"
    emphasis: Optional[list] = None


class ResumeOptimizeRequest(BaseModel):
    """Schema for resume ATS optimization request."""

    resume_id: uuid.UUID
    job_description: str
    target_keywords: Optional[list] = None
