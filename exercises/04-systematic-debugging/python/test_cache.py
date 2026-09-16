import unittest
try:
    from .cache import TTLCache
except (ImportError, ValueError):
    from cache import TTLCache

class MockClock:
    def __init__(self, start_time: float = 1000.0):
        self.current_time = start_time

    def __call__(self) -> float:
        return self.current_time

    def advance(self, seconds: float) -> None:
        self.current_time += seconds


class TestTTLCache(unittest.TestCase):
    def test_basic_set_and_get(self):
        clock = MockClock(100.0)
        cache = TTLCache(default_ttl_seconds=10.0, clock=clock)
        cache.set("user", "alice")
        self.assertEqual(cache.get("user"), "alice")

    def test_missing_key_returns_none(self):
        cache = TTLCache()
        self.assertIsNone(cache.get("nonexistent"))

    def test_expired_entry_is_evicted(self):
        clock = MockClock(100.0)
        cache = TTLCache(default_ttl_seconds=5.0, clock=clock)
        
        # Set with 2.0s TTL
        cache.set("session", "user_123", ttl_seconds=2.0)
        
        # Advance by 1.0s (still valid)
        clock.advance(1.0)
        self.assertEqual(cache.get("session"), "user_123")
        
        # Advance by another 1.5s (total 2.5s -> expired!)
        clock.advance(1.5)
        # Should be evicted and return None
        self.assertIsNone(cache.get("session"))

if __name__ == "__main__":
    unittest.main()
