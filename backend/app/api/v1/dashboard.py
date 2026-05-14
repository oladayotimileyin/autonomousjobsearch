"""Dashboard endpoints for analytics and activity."""

from fastapi import APIRouter, Depends

from app.core.security import get_current_user

router = APIRouter()


@router.get("/stats")
async def get_dashboard_stats(
    current_user: dict = Depends(get_current_user),
) -> dict:
    """Get dashboard statistics overview.

    Args:
        current_user: Current authenticated user.

    Returns:
        Dashboard statistics.
    """
    return {
        "total_applications": 0,
        "total_interviews": 0,
        "total_offers": 0,
        "response_rate": 0.0,
        "active_campaigns": 0,
        "total_leads": 0,
        "emails_sent": 0,
        "open_rate": 0.0,
    }


@router.get("/activity")
async def get_activity_feed(
    current_user: dict = Depends(get_current_user),
    limit: int = 20,
) -> dict:
    """Get recent activity feed.

    Args:
        current_user: Current authenticated user.
        limit: Max number of activities to return.

    Returns:
        Activity feed.
    """
    return {"activities": [], "total": 0}


@router.get("/pipeline")
async def get_pipeline(
    current_user: dict = Depends(get_current_user),
) -> dict:
    """Get job application pipeline overview.

    Args:
        current_user: Current authenticated user.

    Returns:
        Pipeline data.
    """
    return {
        "stages": {
            "saved": 0,
            "applied": 0,
            "screening": 0,
            "interview": 0,
            "offer": 0,
            "rejected": 0,
        }
    }
