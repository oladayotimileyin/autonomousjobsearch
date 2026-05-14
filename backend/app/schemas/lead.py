"""Lead schemas."""

import uuid
from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel


class LeadCreate(BaseModel):
    """Schema for creating a lead."""

    name: str
    email: Optional[str] = None
    title: Optional[str] = None
    company: Optional[str] = None
    linkedin_url: Optional[str] = None
    phone: Optional[str] = None
    location: Optional[str] = None
    source: Optional[str] = None
    notes: Optional[str] = None


class LeadResponse(BaseModel):
    """Schema for lead response."""

    id: uuid.UUID
    name: str
    email: Optional[str] = None
    title: Optional[str] = None
    company: Optional[str] = None
    linkedin_url: Optional[str] = None
    location: Optional[str] = None
    source: Optional[str] = None
    is_verified: bool
    status: str
    enrichment_data: Optional[dict] = None
    created_at: datetime

    class Config:
        """Pydantic config."""

        from_attributes = True


class LeadSearchParams(BaseModel):
    """Schema for lead search parameters."""

    query: Optional[str] = None
    company: Optional[str] = None
    title: Optional[str] = None
    location: Optional[str] = None
    industry: Optional[str] = None
    status: Optional[str] = None
    min_score: Optional[int] = None
    page: int = 1
    page_size: int = 20


class LeadEnrichRequest(BaseModel):
    """Schema for lead enrichment request."""

    lead_id: uuid.UUID
    enrich_email: bool = True
    enrich_company: bool = True
    enrich_social: bool = True


class LeadFindRequest(BaseModel):
    """Schema for AI lead discovery request."""

    target_companies: Optional[List[str]] = None
    target_titles: Optional[List[str]] = None
    target_industries: Optional[List[str]] = None
    location: Optional[str] = None
    max_results: int = 50


class LeadScoreResponse(BaseModel):
    """Schema for lead score response."""

    lead_id: uuid.UUID
    score: int
    factors: Optional[dict] = None
    scoring_model: Optional[str] = None
    created_at: datetime

    class Config:
        """Pydantic config."""

        from_attributes = True
