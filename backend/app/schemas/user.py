"""User and UserProfile schemas."""

import uuid
from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    """Schema for creating a new user."""

    email: str
    clerk_id: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None


class UserUpdate(BaseModel):
    """Schema for updating a user."""

    first_name: Optional[str] = None
    last_name: Optional[str] = None
    is_active: Optional[bool] = None


class UserProfileSchema(BaseModel):
    """Schema for user profile data."""

    headline: Optional[str] = None
    summary: Optional[str] = None
    skills: Optional[List[str]] = None
    experience_years: Optional[int] = None
    education: Optional[List[dict]] = None
    work_experience: Optional[List[dict]] = None
    target_roles: Optional[List[str]] = None
    target_industries: Optional[List[str]] = None
    target_locations: Optional[List[str]] = None
    salary_expectation_min: Optional[int] = None
    salary_expectation_max: Optional[int] = None
    remote_preference: Optional[str] = None
    linkedin_url: Optional[str] = None
    github_url: Optional[str] = None
    portfolio_url: Optional[str] = None


class UserResponse(BaseModel):
    """Schema for user response."""

    id: uuid.UUID
    email: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    is_active: bool
    subscription_tier: str
    created_at: datetime
    profile: Optional[UserProfileSchema] = None

    class Config:
        """Pydantic config."""

        from_attributes = True


class UserStatsResponse(BaseModel):
    """Schema for user statistics."""

    total_applications: int = 0
    total_saved_jobs: int = 0
    total_resumes: int = 0
    total_campaigns: int = 0
    active_campaigns: int = 0
    total_leads: int = 0
