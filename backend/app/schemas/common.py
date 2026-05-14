"""Common schemas for API responses and pagination."""

from typing import Any, Generic, List, Optional, TypeVar

from pydantic import BaseModel

T = TypeVar("T")


class PaginatedResponse(BaseModel, Generic[T]):
    """Paginated response schema."""

    items: List[T]
    total: int
    page: int
    page_size: int
    total_pages: int

    class Config:
        """Pydantic config."""

        from_attributes = True


class APIResponse(BaseModel):
    """Standard API response wrapper."""

    success: bool = True
    message: Optional[str] = None
    data: Optional[Any] = None


class ErrorResponse(BaseModel):
    """Error response schema."""

    error: dict

    class Config:
        """Pydantic config."""

        json_schema_extra = {
            "example": {
                "error": {
                    "message": "An error occurred",
                    "type": "ValidationError",
                }
            }
        }
