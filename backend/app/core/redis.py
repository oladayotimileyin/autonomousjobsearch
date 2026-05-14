"""Redis connection pool and cache helpers."""

import json
from typing import Any, Optional

import redis.asyncio as redis

from app.core.config import settings

redis_pool = redis.ConnectionPool.from_url(
    settings.REDIS_URL,
    decode_responses=True,
)

redis_client = redis.Redis(connection_pool=redis_pool)


async def get_redis() -> redis.Redis:
    """Get a Redis client instance.

    Returns:
        Redis client connected to the configured Redis instance.
    """
    return redis_client


async def cache_get(key: str) -> Optional[Any]:
    """Get a value from the cache.

    Args:
        key: Cache key to retrieve.

    Returns:
        Cached value or None if not found.
    """
    value = await redis_client.get(key)
    if value is not None:
        try:
            return json.loads(value)
        except (json.JSONDecodeError, TypeError):
            return value
    return None


async def cache_set(key: str, value: Any, ttl: Optional[int] = None) -> None:
    """Set a value in the cache.

    Args:
        key: Cache key.
        value: Value to cache (will be JSON serialized).
        ttl: Time-to-live in seconds. Defaults to configured TTL.
    """
    ttl = ttl or settings.REDIS_CACHE_TTL
    serialized = json.dumps(value) if not isinstance(value, str) else value
    await redis_client.setex(key, ttl, serialized)


async def cache_delete(key: str) -> None:
    """Delete a value from the cache.

    Args:
        key: Cache key to delete.
    """
    await redis_client.delete(key)


async def cache_invalidate_pattern(pattern: str) -> None:
    """Invalidate all cache keys matching a pattern.

    Args:
        pattern: Glob-style pattern for keys to invalidate.
    """
    async for key in redis_client.scan_iter(match=pattern):
        await redis_client.delete(key)
