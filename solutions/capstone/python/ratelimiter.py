import time
from typing import Optional, Callable, Dict

class TokenBucketRateLimiter:
    """
    In-memory Token Bucket Rate Limiter.
    - capacity: maximum burst token count
    - refill_rate: tokens added per second
    - clock: callable returning current timestamp in seconds (injectable for testing)
    """
    def __init__(self, capacity: float, refill_rate: float, clock: Optional[Callable[[], float]] = None):
        if capacity <= 0 or refill_rate <= 0:
            raise ValueError("Capacity and refill_rate must be positive numbers.")
        self.capacity = float(capacity)
        self.refill_rate = float(refill_rate)
        self.clock = clock if clock is not None else time.time
        # key -> {"tokens": float, "last_refill": float}
        self.buckets: Dict[str, Dict[str, float]] = {}

    def _refill(self, key: str, now: float) -> None:
        if key not in self.buckets:
            self.buckets[key] = {
                "tokens": self.capacity,
                "last_refill": now
            }
            return

        bucket = self.buckets[key]
        elapsed = now - bucket["last_refill"]
        if elapsed > 0:
            added_tokens = elapsed * self.refill_rate
            bucket["tokens"] = min(self.capacity, bucket["tokens"] + added_tokens)
            bucket["last_refill"] = now

    def allow_request(self, key: str, tokens: float = 1.0) -> bool:
        """
        Check if `tokens` can be consumed for `key`.
        Returns True if allowed (and consumes tokens), False if rate limited.
        """
        if tokens <= 0:
            return True
        if tokens > self.capacity:
            return False

        now = self.clock()
        self._refill(key, now)

        bucket = self.buckets[key]
        if bucket["tokens"] >= tokens:
            bucket["tokens"] -= tokens
            return True
        return False

    def get_tokens(self, key: str) -> float:
        """Returns the current available tokens for a given key after refill."""
        now = self.clock()
        self._refill(key, now)
        return self.buckets[key]["tokens"]
