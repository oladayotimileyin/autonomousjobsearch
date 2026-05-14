"""Pydantic schemas module."""

from app.schemas.common import APIResponse, ErrorResponse, PaginatedResponse

__all__ = [
    "APIResponse",
    "ErrorResponse",
    "PaginatedResponse",
]
