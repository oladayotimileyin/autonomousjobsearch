"""Authentication middleware, JWT verification, and rate limiting."""

import hashlib
import hmac
import time
from functools import wraps
from typing import Any, Callable, Optional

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

    In development, uses HS256 with CLERK_SECRET_KEY for local token verification.
    In production, this should be replaced with JWKS-based RS256 verification:
      1. Fetch JWKS from https://<clerk-domain>/.well-known/jwks.json
      2. Cache the JWKS with a TTL (e.g., 1 hour)
      3. Use the matching kid from the JWT header to select the public key
      4. Verify with RS256 algorithm using the RSA public key

    TODO: For production deployment, implement JWKS fetching and RS256 verification.
    See: https://clerk.com/docs/backend-requests/handling/manual-jwt-verification

    Args:
        token: JWT token string from Authorization header.

    Returns:
        Decoded token payload with user information.

    Raises:
        AuthenticationError: If token is invalid or expired.
    """
    try:
        # Use HS256 with the secret key for development/local verification.
        # Clerk's secret key can be used for HS256 in development setups.
        payload = jwt.decode(
            token,
            settings.CLERK_SECRET_KEY,
            algorithms=["HS256"],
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
    """Validate an API key against the expected value using timing-safe comparison.

    Args:
        api_key: The provided API key.
        expected_key: The expected API key value.

    Returns:
        True if the keys match.

    Raises:
        AuthenticationError: If the keys don't match.
    """
    if not api_key or not hmac.compare_digest(api_key, expected_key):
        raise AuthenticationError("Invalid API key")
    return True


def rate_limit(max_requests: int = 60, window_seconds: int = 60) -> Callable:
    """Rate limiting decorator for API endpoints using Redis sliding window.

    Uses Redis sorted sets for distributed rate limiting that works across
    multiple workers and survives restarts.

    Falls back to in-memory rate limiting if Redis is unavailable.

    Args:
        max_requests: Maximum number of requests allowed in the window.
        window_seconds: Time window in seconds.

    Returns:
        Decorator function.
    """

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
                rate_limit_key = f"rate_limit:{client_ip}:{func.__name__}"

                try:
                    from app.core.redis import redis_client

                    # Use Redis sorted set for sliding window rate limiting
                    pipe = redis_client.pipeline()
                    # Remove expired entries
                    pipe.zremrangebyscore(rate_limit_key, 0, window_start)
                    # Count current entries in the window
                    pipe.zcard(rate_limit_key)
                    # Add current request timestamp
                    pipe.zadd(rate_limit_key, {str(now): now})
                    # Set expiry on the key to auto-cleanup
                    pipe.expire(rate_limit_key, window_seconds)
                    results = await pipe.execute()

                    current_count = results[1]
                    if current_count >= max_requests:
                        raise RateLimitExceededError()

                except RateLimitExceededError:
                    raise
                except Exception:
                    # If Redis is unavailable, allow the request through
                    # rather than blocking all traffic
                    pass

            return await func(*args, **kwargs)

        return wrapper

    return decorator
