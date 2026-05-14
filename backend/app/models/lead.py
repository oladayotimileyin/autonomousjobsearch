"""Lead and LeadScore models."""

import uuid
from typing import Optional

from sqlalchemy import ForeignKey, Integer, JSON, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin


class Lead(TimestampMixin, Base):
    """Lead/contact model for outreach campaigns."""

    __tablename__ = "leads"

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id"), nullable=False
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    title: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    company: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    linkedin_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    phone: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    location: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    source: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    enrichment_data: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    is_verified: Mapped[bool] = mapped_column(default=False)
    status: Mapped[str] = mapped_column(String(50), default="new")

    # Relationships
    scores: Mapped[list["LeadScore"]] = relationship(
        "LeadScore", back_populates="lead"
    )
    campaign_emails: Mapped[list["CampaignEmail"]] = relationship(  # noqa: F821
        "CampaignEmail", back_populates="lead"
    )


class LeadScore(TimestampMixin, Base):
    """Lead scoring model."""

    __tablename__ = "lead_scores"

    lead_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("leads.id"), nullable=False
    )
    score: Mapped[int] = mapped_column(Integer, nullable=False)
    factors: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    scoring_model: Mapped[Optional[str]] = mapped_column(
        String(100), nullable=True
    )

    # Relationships
    lead: Mapped["Lead"] = relationship("Lead", back_populates="scores")
