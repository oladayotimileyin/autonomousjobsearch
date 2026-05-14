"""Interview schemas."""

import uuid
from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel


class InterviewPrepCreate(BaseModel):
    """Schema for creating interview preparation."""

    job_id: Optional[uuid.UUID] = None
    company: Optional[str] = None
    role: Optional[str] = None
    interview_type: Optional[str] = "behavioral"
    difficulty_level: Optional[str] = "medium"


class InterviewPrepResponse(BaseModel):
    """Schema for interview prep response."""

    id: uuid.UUID
    company: Optional[str] = None
    role: Optional[str] = None
    questions: Optional[List[dict]] = None
    answers: Optional[List[dict]] = None
    tips: Optional[str] = None
    interview_type: Optional[str] = None
    difficulty_level: Optional[str] = None
    created_at: datetime

    class Config:
        """Pydantic config."""

        from_attributes = True


class MockInterviewRequest(BaseModel):
    """Schema for mock interview request."""

    job_id: Optional[uuid.UUID] = None
    company: Optional[str] = None
    role: Optional[str] = None
    interview_type: str = "behavioral"
    num_questions: int = 5
    difficulty: str = "medium"


class MockInterviewResponse(BaseModel):
    """Schema for mock interview response."""

    questions: List[dict]
    tips: List[str]
    suggested_frameworks: Optional[List[str]] = None
