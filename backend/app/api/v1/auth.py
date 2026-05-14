"""Authentication endpoints."""

from fastapi import APIRouter, Depends

from app.core.security import get_current_user
from app.schemas.user import UserCreate, UserResponse

router = APIRouter()


@router.post("/register", response_model=UserResponse)
async def register(user_data: UserCreate) -> dict:
    """Register a new user.

    Args:
        user_data: User creation data.

    Returns:
        Created user data.
    """
    # In production, this creates the user record after Clerk authentication
    return {
        "id": "00000000-0000-0000-0000-000000000000",
        "email": user_data.email,
        "first_name": user_data.first_name,
        "last_name": user_data.last_name,
        "is_active": True,
        "subscription_tier": "free",
        "created_at": "2024-01-01T00:00:00Z",
    }


@router.post("/login")
async def login() -> dict:
    """Login endpoint (handled by Clerk on frontend).

    Returns:
        Login status.
    """
    return {"message": "Login is handled by Clerk on the frontend"}


@router.post("/refresh")
async def refresh_token() -> dict:
    """Refresh authentication token.

    Returns:
        Refreshed token data.
    """
    return {"message": "Token refresh is handled by Clerk SDK"}


@router.get("/me", response_model=UserResponse)
async def get_me(current_user: dict = Depends(get_current_user)) -> dict:
    """Get current authenticated user.

    Args:
        current_user: Current authenticated user from JWT.

    Returns:
        Current user data.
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
