"""User management endpoints."""

from fastapi import APIRouter, Depends

from app.core.security import get_current_user
from app.schemas.user import UserProfileSchema, UserResponse, UserStatsResponse, UserUpdate

router = APIRouter()


@router.get("/me", response_model=UserResponse)
async def get_current_user_profile(
    current_user: dict = Depends(get_current_user),
) -> dict:
    """Get the current user's profile.

    Args:
        current_user: Current authenticated user.

    Returns:
        User profile data.
    """
    return {
        "id": current_user["user_id"],
        "email": "user@example.com",
        "first_name": None,
        "last_name": None,
        "is_active": True,
        "subscription_tier": "free",
        "created_at": "2024-01-01T00:00:00Z",
    }


@router.put("/me", response_model=UserResponse)
async def update_user(
    user_data: UserUpdate,
    current_user: dict = Depends(get_current_user),
) -> dict:
    """Update current user information.

    Args:
        user_data: User update data.
        current_user: Current authenticated user.

    Returns:
        Updated user data.
    """
    return {
        "id": current_user["user_id"],
        "email": "user@example.com",
        "first_name": user_data.first_name,
        "last_name": user_data.last_name,
        "is_active": True,
        "subscription_tier": "free",
        "created_at": "2024-01-01T00:00:00Z",
    }


@router.put("/me/profile")
async def update_user_profile(
    profile_data: UserProfileSchema,
    current_user: dict = Depends(get_current_user),
) -> dict:
    """Update user career profile.

    Args:
        profile_data: Profile update data.
        current_user: Current authenticated user.

    Returns:
        Updated profile data.
    """
    return {"message": "Profile updated", "data": profile_data.model_dump()}


@router.get("/me/stats", response_model=UserStatsResponse)
async def get_user_stats(
    current_user: dict = Depends(get_current_user),
) -> dict:
    """Get user statistics and metrics.

    Args:
        current_user: Current authenticated user.

    Returns:
        User statistics.
    """
    return {
        "total_applications": 0,
        "total_saved_jobs": 0,
        "total_resumes": 0,
        "total_campaigns": 0,
        "active_campaigns": 0,
        "total_leads": 0,
    }
