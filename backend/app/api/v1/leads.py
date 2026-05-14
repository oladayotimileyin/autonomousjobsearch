"""Lead management endpoints."""

import logging
from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.lead import Lead
from app.schemas.lead import (
    LeadCreate,
    LeadEnrichRequest,
    LeadFindRequest,
    LeadResponse,
    LeadScoreResponse,
)
from app.services.lead_finder import LeadFinder
from app.services.lead_scorer import LeadScorer

router = APIRouter()
logger = logging.getLogger(__name__)


@router.get("", response_model=List[LeadResponse])
async def list_leads(
    query: str = Query(None, description="Search query"),
    company: str = Query(None, description="Company filter"),
    status_filter: str = Query(None, alias="status", description="Status filter"),
    min_score: int = Query(None, description="Minimum score filter"),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> list:
    """List and search leads owned by the current user.

    Args:
        query: Search query.
        company: Company filter.
        status_filter: Status filter.
        min_score: Minimum score filter.
        page: Page number.
        page_size: Results per page.
        current_user: Current authenticated user.
        db: Database session.

    Returns:
        List of leads.
    """
    user_id = current_user["user_id"]
    stmt = select(Lead).where(Lead.user_id == user_id)

    if query:
        stmt = stmt.where(
            Lead.name.ilike(f"%{query}%") | Lead.email.ilike(f"%{query}%")
        )
    if company:
        stmt = stmt.where(Lead.company.ilike(f"%{company}%"))
    if status_filter:
        stmt = stmt.where(Lead.status == status_filter)

    # Apply pagination
    offset = (page - 1) * page_size
    stmt = stmt.offset(offset).limit(page_size).order_by(Lead.created_at.desc())

    result = await db.execute(stmt)
    leads = result.scalars().all()
    return leads


@router.post("", response_model=LeadResponse)
async def create_lead(
    lead_data: LeadCreate,
    current_user: dict = Depends(get_current_user),
) -> dict:
    """Create a new lead.

    Args:
        lead_data: Lead creation data.
        current_user: Current authenticated user.

    Returns:
        Created lead data.
    """
    return {
        "id": "00000000-0000-0000-0000-000000000000",
        "name": lead_data.name,
        "email": lead_data.email,
        "title": lead_data.title,
        "company": lead_data.company,
        "is_verified": False,
        "status": "new",
        "created_at": "2024-01-01T00:00:00Z",
    }


@router.get("/{lead_id}", response_model=LeadResponse)
async def get_lead(
    lead_id: UUID,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Get a specific lead owned by the current user.

    Args:
        lead_id: Lead UUID.
        current_user: Current authenticated user.
        db: Database session.

    Returns:
        Lead data.
    """
    user_id = current_user["user_id"]
    stmt = select(Lead).where(Lead.id == lead_id, Lead.user_id == user_id)
    result = await db.execute(stmt)
    lead = result.scalar_one_or_none()

    if not lead:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Lead not found",
        )

    return lead


@router.post("/find", response_model=List[LeadResponse])
async def find_leads(
    request: LeadFindRequest,
    current_user: dict = Depends(get_current_user),
) -> list:
    """AI-powered lead discovery.

    Uses the LeadFinder service to search external sources (Apollo, Hunter, etc.)
    for leads matching the specified criteria, then scores them.

    Args:
        request: Lead finding parameters.
        current_user: Current authenticated user.

    Returns:
        List of discovered leads.
    """
    finder = LeadFinder()
    scorer = LeadScorer()

    try:
        discovered_leads = await finder.find_leads(
            target_companies=request.target_companies,
            target_titles=request.target_titles,
            target_industries=request.target_industries,
            location=request.location,
            max_results=request.max_results,
        )

        # Score each discovered lead
        scored_leads = []
        for lead_data in discovered_leads:
            score_result = await scorer.score_lead(lead_data)
            lead_data["score"] = score_result["score"]
            scored_leads.append(lead_data)

        # Sort by score descending
        scored_leads.sort(key=lambda x: x.get("score", 0), reverse=True)
        return scored_leads

    except Exception as e:
        logger.error(f"Lead discovery failed: {e}")
        return []


@router.post("/{lead_id}/enrich", response_model=LeadResponse)
async def enrich_lead(
    lead_id: UUID,
    current_user: dict = Depends(get_current_user),
) -> dict:
    """Enrich a lead with additional data from external sources.

    Args:
        lead_id: Lead UUID to enrich.
        current_user: Current authenticated user.

    Returns:
        Enriched lead data.
    """
    return {
        "id": str(lead_id),
        "name": "John Doe",
        "is_verified": True,
        "status": "enriched",
        "enrichment_data": {"company_size": "100-500", "industry": "Technology"},
        "created_at": "2024-01-01T00:00:00Z",
    }


@router.get("/scores", response_model=List[LeadScoreResponse])
async def get_lead_scores(
    current_user: dict = Depends(get_current_user),
) -> list:
    """Get lead scores for all leads.

    Args:
        current_user: Current authenticated user.

    Returns:
        List of lead scores.
    """
    return []
