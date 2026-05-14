"""Campaign, CampaignStep, and CampaignEmail models."""

import uuid
from datetime import datetime
from typing import Optional

from sqlalchemy import DateTime, ForeignKey, Integer, JSON, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin


class Campaign(TimestampMixin, Base):
    """Outreach campaign model."""

    __tablename__ = "campaigns"

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id"), nullable=False
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    status: Mapped[str] = mapped_column(String(50), default="draft")
    campaign_type: Mapped[str] = mapped_column(String(50), default="email")
    target_audience: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    settings: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    started_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    completed_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), nullable=True
    )

    # Relationships
    user: Mapped["User"] = relationship("User", back_populates="campaigns")  # noqa: F821
    steps: Mapped[list["CampaignStep"]] = relationship(
        "CampaignStep", back_populates="campaign", order_by="CampaignStep.order"
    )
    emails: Mapped[list["CampaignEmail"]] = relationship(
        "CampaignEmail", back_populates="campaign"
    )


class CampaignStep(TimestampMixin, Base):
    """Campaign step/sequence model."""

    __tablename__ = "campaign_steps"

    campaign_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("campaigns.id"), nullable=False
    )
    order: Mapped[int] = mapped_column(Integer, nullable=False)
    step_type: Mapped[str] = mapped_column(String(50), default="email")
    template: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    subject_template: Mapped[Optional[str]] = mapped_column(
        String(500), nullable=True
    )
    delay_days: Mapped[int] = mapped_column(Integer, default=0)
    conditions: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)

    # Relationships
    campaign: Mapped["Campaign"] = relationship("Campaign", back_populates="steps")
    emails: Mapped[list["CampaignEmail"]] = relationship(
        "CampaignEmail", back_populates="step"
    )


class CampaignEmail(TimestampMixin, Base):
    """Campaign email tracking model."""

    __tablename__ = "campaign_emails"

    campaign_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("campaigns.id"), nullable=False
    )
    step_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("campaign_steps.id"), nullable=False
    )
    lead_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("leads.id"), nullable=False
    )
    status: Mapped[str] = mapped_column(String(50), default="pending")
    subject: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    body: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    sent_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    opened_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    clicked_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    replied_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    bounced_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), nullable=True
    )

    # Relationships
    campaign: Mapped["Campaign"] = relationship("Campaign", back_populates="emails")
    step: Mapped["CampaignStep"] = relationship(
        "CampaignStep", back_populates="emails"
    )
    lead: Mapped["Lead"] = relationship("Lead", back_populates="campaign_emails")  # noqa: F821
