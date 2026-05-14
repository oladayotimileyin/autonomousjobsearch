"""User and UserProfile models."""

import uuid
from datetime import datetime
from typing import List, Optional

from sqlalchemy import JSON, DateTime, ForeignKey, String, Text, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin


class User(TimestampMixin, Base):
    """User account model."""

    __tablename__ = "users"

    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    clerk_id: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    first_name: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    last_name: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    is_active: Mapped[bool] = mapped_column(default=True)
    subscription_tier: Mapped[str] = mapped_column(String(50), default="free")
    last_login: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), nullable=True
    )

    # Relationships
    profile: Mapped[Optional["UserProfile"]] = relationship(
        "UserProfile", back_populates="user", uselist=False
    )
    resumes: Mapped[List["Resume"]] = relationship(  # noqa: F821
        "Resume", back_populates="user"
    )
    cover_letters: Mapped[List["CoverLetter"]] = relationship(  # noqa: F821
        "CoverLetter", back_populates="user"
    )
    job_applications: Mapped[List["JobApplication"]] = relationship(  # noqa: F821
        "JobApplication", back_populates="user"
    )
    saved_jobs: Mapped[List["SavedJob"]] = relationship(  # noqa: F821
        "SavedJob", back_populates="user"
    )
    campaigns: Mapped[List["Campaign"]] = relationship(  # noqa: F821
        "Campaign", back_populates="user"
    )


class UserProfile(TimestampMixin, Base):
    """User profile with career preferences."""

    __tablename__ = "user_profiles"

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id"), unique=True, nullable=False
    )
    headline: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    summary: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    skills: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    experience_years: Mapped[Optional[int]] = mapped_column(nullable=True)
    education: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    work_experience: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    target_roles: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    target_industries: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    target_locations: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    salary_expectation_min: Mapped[Optional[int]] = mapped_column(nullable=True)
    salary_expectation_max: Mapped[Optional[int]] = mapped_column(nullable=True)
    remote_preference: Mapped[Optional[str]] = mapped_column(
        String(50), nullable=True
    )
    linkedin_url: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    github_url: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    portfolio_url: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)

    # Relationships
    user: Mapped["User"] = relationship("User", back_populates="profile")
