"""InterviewPrep model."""

import uuid
from typing import Optional

from sqlalchemy import ForeignKey, JSON, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base, TimestampMixin


class InterviewPrep(TimestampMixin, Base):
    """Interview preparation model."""

    __tablename__ = "interview_preps"

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id"), nullable=False
    )
    job_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), ForeignKey("jobs.id"), nullable=True
    )
    company: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    role: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    questions: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    answers: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    tips: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    interview_type: Mapped[Optional[str]] = mapped_column(
        String(50), nullable=True
    )
    difficulty_level: Mapped[Optional[str]] = mapped_column(
        String(50), nullable=True
    )
    feedback: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
