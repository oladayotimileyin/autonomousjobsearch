"""Authentication middleware, JWT verification, and rate limiting."""

import time
from functools import wraps
from typing import Any, Callable, Optional

import httpx
from fastapi import Depends, HTTPException, Request, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt

from app.core.config import settings

security_scheme = HTTPBearer()


class AuthenticationError(HTTPException):
    """Authentication failed."""

    def __init__(self, detail: str = "Could not validate credentials"):
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=detail,
            headers={"WWW-Authenticate": "Bearer"},
        )


class RateLimitExceededError(HTTPException):
    """Rate limit exceeded."""

    def __init__(self, detail: str = "Rate limit exceeded"):
        super().__init__(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail=detail,
        )


async def verify_clerk_token(token: str) -> dict:
    """Verify a Clerk JWT token and return the payload.

    Args:
        token: JWT token string from Authorization header.

    Returns:
        Decoded token payload with user information.

    Raises:
        AuthenticationError: If token is invalid or expired.
    """
    try:
        # Clerk uses RS256 with JWKS
        # In production, fetch JWKS from Clerk's well-known endpoint
        payload = jwt.decode(
            token,
            settings.CLERK_SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM],
            options={"verify_aud": False},
        )
        return payload
    except JWTError as e:
        raise AuthenticationError(f"Invalid token: {str(e)}")


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
) -> dict:
    """Get the current authenticated user from the JWT token.

    Args:
        credentials: HTTP Bearer credentials from the request.

    Returns:
        User payload from the verified token.

    Raises:
        AuthenticationError: If credentials are invalid.
    """
    if not credentials:
        raise AuthenticationError("No credentials provided")

    payload = await verify_clerk_token(credentials.credentials)
    user_id = payload.get("sub")
    if not user_id:
        raise AuthenticationError("Invalid token payload")

    return {"user_id": user_id, "payload": payload}


def validate_api_key(api_key: str, expected_key: str) -> bool:
    """Validate an API key against the expected value.

    Args:
        api_key: The provided API key.
        expected_key: The expected API key value.

    Returns:
        True if the keys match.

    Raises:
        AuthenticationError: If the keys don't match.
    """
    if not api_key or api_key != expected_key:
        raise AuthenticationError("Invalid API key")
    return True


def rate_limit(max_requests: int = 60, window_seconds: int = 60) -> Callable:
    """Rate limiting decorator for API endpoints.

    Uses a simple in-memory sliding window approach.
    In production, use Redis-based rate limiting.

    Args:
        max_requests: Maximum number of requests allowed in the window.
        window_seconds: Time window in seconds.

    Returns:
        Decorator function.
    """
    requests: dict[str, list[float]] = {}

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        async def wrapper(*args: Any, **kwargs: Any) -> Any:
            request: Optional[Request] = kwargs.get("request")
            if request is None:
                for arg in args:
                    if isinstance(arg, Request):
                        request = arg
                        break

            if request:
                client_ip = request.client.host if request.client else "unknown"
                now = time.time()
                window_start = now - window_seconds

                if client_ip not in requests:
                    requests[client_ip] = []

                # Remove expired timestamps
                requests[client_ip] = [
                    ts for ts in requests[client_ip] if ts > window_start
                ]

                if len(requests[client_ip]) >= max_requests:
                    raise RateLimitExceededError()

                requests[client_ip].append(now)

            return await func(*args, **kwargs)

        return wrapper

    return decorator
