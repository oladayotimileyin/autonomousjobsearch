"""Campaign schemas."""

import uuid
from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel


class CampaignStepCreate(BaseModel):
    """Schema for creating a campaign step."""

    order: int
    step_type: str = "email"
    template: Optional[str] = None
    subject_template: Optional[str] = None
    delay_days: int = 0
    conditions: Optional[dict] = None


class CampaignCreate(BaseModel):
    """Schema for creating a campaign."""

    name: str
    description: Optional[str] = None
    campaign_type: str = "email"
    target_audience: Optional[dict] = None
    settings: Optional[dict] = None
    steps: Optional[List[CampaignStepCreate]] = None


class CampaignResponse(BaseModel):
    """Schema for campaign response."""

    id: uuid.UUID
    name: str
    description: Optional[str] = None
    status: str
    campaign_type: str
    target_audience: Optional[dict] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    created_at: datetime
    steps: Optional[List[dict]] = None

    class Config:
        """Pydantic config."""

        from_attributes = True


class CampaignUpdate(BaseModel):
    """Schema for updating a campaign."""

    name: Optional[str] = None
    description: Optional[str] = None
    target_audience: Optional[dict] = None
    settings: Optional[dict] = None


class CampaignAnalyticsResponse(BaseModel):
    """Schema for campaign analytics."""

    campaign_id: uuid.UUID
    total_emails_sent: int = 0
    total_opened: int = 0
    total_clicked: int = 0
    total_replied: int = 0
    total_bounced: int = 0
    open_rate: float = 0.0
    click_rate: float = 0.0
    reply_rate: float = 0.0
    bounce_rate: float = 0.0


class EmailGenerateRequest(BaseModel):
    """Schema for AI email generation."""

    lead_id: uuid.UUID
    campaign_type: str = "cold_outreach"
    tone: str = "professional"
    key_points: Optional[List[str]] = None
    job_context: Optional[str] = None
    previous_emails: Optional[List[str]] = None
