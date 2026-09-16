import time
from typing import Any, Optional, Callable

class TTLCache:
    def __init__(self, default_ttl_seconds: float = 60.0, clock: Optional[Callable[[], float]] = None):
        self.default_ttl = default_ttl_seconds
        self.clock = clock if clock is not None else time.time
        self._store = {}

    def set(self, key: str, value: Any, ttl_seconds: Optional[float] = None) -> None:
        ttl = ttl_seconds if ttl_seconds is not None else self.default_ttl
        now = self.clock()
        # Fixed: ttl is already in seconds, matching self.clock()
        expires_at = now + ttl
        self._store[key] = (value, expires_at)

    def get(self, key: str) -> Optional[Any]:
        if key not in self._store:
            return None
        value, expires_at = self._store[key]
        now = self.clock()
        if now >= expires_at:
            del self._store[key]
            return None
        return value

    def size(self) -> int:
        now = self.clock()
        expired_keys = [k for k, (_, exp) in self._store.items() if now >= exp]
        for k in expired_keys:
            del self._store[k]
        return len(self._store)
