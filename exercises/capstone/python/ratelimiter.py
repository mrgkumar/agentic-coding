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
        # Key -> {"tokens": float, "last_refill": float}
        self.buckets: Dict[str, Dict[str, float]] = {}

    def allow_request(self, key: str, tokens: float = 1.0) -> bool:
        """
        Check if `tokens` can be consumed for `key`.
        Returns True if allowed (and consumes tokens), False if rate limited.
        """
        raise NotImplementedError("Implement during Capstone Stage 3 with @implementation-coach")

    def get_tokens(self, key: str) -> float:
        """Returns the current available tokens for a given key after refill."""
        raise NotImplementedError("Implement during Capstone Stage 3 with @implementation-coach")
