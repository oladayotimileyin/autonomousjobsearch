"""Rate limiter with sliding window algorithm."""

import time
from collections import defaultdict
from typing import Optional


class RateLimiter:
    """Sliding window rate limiter.

    Tracks request counts within a sliding time window to enforce
    rate limits per client/key.
    """

    def __init__(
        self,
        max_requests: int = 60,
        window_seconds: int = 60,
    ) -> None:
        """Initialize the rate limiter.

        Args:
            max_requests: Maximum requests allowed in the window.
            window_seconds: Time window size in seconds.
        """
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self._requests: dict[str, list[float]] = defaultdict(list)

    def is_allowed(self, key: str) -> bool:
        """Check if a request is allowed for the given key.

        Args:
            key: Identifier for the rate limit bucket (e.g., IP, user_id).

        Returns:
            True if the request is allowed, False if rate limited.
        """
        now = time.time()
        window_start = now - self.window_seconds

        # Remove expired entries
        self._requests[key] = [
            ts for ts in self._requests[key] if ts > window_start
        ]

        if len(self._requests[key]) >= self.max_requests:
            return False

        self._requests[key].append(now)
        return True

    def get_remaining(self, key: str) -> int:
        """Get remaining requests for a key.

        Args:
            key: Rate limit bucket key.

        Returns:
            Number of requests remaining in the current window.
        """
        now = time.time()
        window_start = now - self.window_seconds

        self._requests[key] = [
            ts for ts in self._requests[key] if ts > window_start
        ]

        return max(0, self.max_requests - len(self._requests[key]))

    def get_reset_time(self, key: str) -> Optional[float]:
        """Get the time when the rate limit resets.

        Args:
            key: Rate limit bucket key.

        Returns:
            Seconds until the oldest request expires, or None if not limited.
        """
        if not self._requests.get(key):
            return None

        oldest = min(self._requests[key])
        reset_time = oldest + self.window_seconds - time.time()
        return max(0, reset_time)

    def reset(self, key: str) -> None:
        """Reset the rate limit for a key.

        Args:
            key: Rate limit bucket key to reset.
        """
        self._requests.pop(key, None)
