import unittest
try:
    from .ratelimiter import TokenBucketRateLimiter
except (ImportError, ValueError):
    from ratelimiter import TokenBucketRateLimiter

class MockClock:
    def __init__(self, start_time: float = 1000.0):
        self.time = start_time

    def __call__(self) -> float:
        return self.time

    def advance(self, seconds: float) -> None:
        self.time += seconds


class TestTokenBucketRateLimiter(unittest.TestCase):
    def test_reject_non_positive_parameters(self):
        with self.assertRaises(ValueError):
            TokenBucketRateLimiter(capacity=0, refill_rate=1.0)
        with self.assertRaises(ValueError):
            TokenBucketRateLimiter(capacity=10, refill_rate=-1.0)

    def test_initial_bucket_starts_full(self):
        clock = MockClock()
        limiter = TokenBucketRateLimiter(capacity=5.0, refill_rate=1.0, clock=clock)
        self.assertEqual(limiter.get_tokens("user-1"), 5.0)

    def test_burst_consumption_until_exhaustion(self):
        clock = MockClock()
        limiter = TokenBucketRateLimiter(capacity=3.0, refill_rate=1.0, clock=clock)
        
        # 3 tokens available: consume all 3
        self.assertTrue(limiter.allow_request("user-1", 1.0))
        self.assertTrue(limiter.allow_request("user-1", 1.0))
        self.assertTrue(limiter.allow_request("user-1", 1.0))
        
        # 4th request must be rejected
        self.assertFalse(limiter.allow_request("user-1", 1.0))

    def test_refill_over_time(self):
        clock = MockClock()
        # 2 tokens max, refills 1 token per second
        limiter = TokenBucketRateLimiter(capacity=2.0, refill_rate=1.0, clock=clock)
        
        self.assertTrue(limiter.allow_request("user-1", 2.0))
        self.assertFalse(limiter.allow_request("user-1", 1.0))
        
        # Advance clock by 1 second -> exactly 1 token should refill
        clock.advance(1.0)
        self.assertTrue(limiter.allow_request("user-1", 1.0))
        self.assertFalse(limiter.allow_request("user-1", 1.0))

    def test_refill_capped_at_capacity(self):
        clock = MockClock()
        limiter = TokenBucketRateLimiter(capacity=5.0, refill_rate=2.0, clock=clock)
        
        # Advance 100 seconds
        clock.advance(100.0)
        # Should be capped at capacity (5.0)
        self.assertEqual(limiter.get_tokens("user-1"), 5.0)

    def test_multi_key_isolation(self):
        clock = MockClock()
        limiter = TokenBucketRateLimiter(capacity=1.0, refill_rate=0.1, clock=clock)
        
        # Exhaust user-1
        self.assertTrue(limiter.allow_request("user-1", 1.0))
        self.assertFalse(limiter.allow_request("user-1", 1.0))
        
        # user-2 should be unaffected
        self.assertTrue(limiter.allow_request("user-2", 1.0))
        self.assertFalse(limiter.allow_request("user-2", 1.0))

if __name__ == "__main__":
    unittest.main()
