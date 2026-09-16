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


class TestTokenBucketRateLimiterSolution(unittest.TestCase):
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
        
        self.assertTrue(limiter.allow_request("user-1", 1.0))
        self.assertTrue(limiter.allow_request("user-1", 1.0))
        self.assertTrue(limiter.allow_request("user-1", 1.0))
        
        self.assertFalse(limiter.allow_request("user-1", 1.0))

    def test_refill_over_time(self):
        clock = MockClock()
        limiter = TokenBucketRateLimiter(capacity=2.0, refill_rate=1.0, clock=clock)
        
        self.assertTrue(limiter.allow_request("user-1", 2.0))
        self.assertFalse(limiter.allow_request("user-1", 1.0))
        
        clock.advance(1.0)
        self.assertTrue(limiter.allow_request("user-1", 1.0))
        self.assertFalse(limiter.allow_request("user-1", 1.0))

    def test_refill_capped_at_capacity(self):
        clock = MockClock()
        limiter = TokenBucketRateLimiter(capacity=5.0, refill_rate=2.0, clock=clock)
        
        clock.advance(100.0)
        self.assertEqual(limiter.get_tokens("user-1"), 5.0)

    def test_multi_key_isolation(self):
        clock = MockClock()
        limiter = TokenBucketRateLimiter(capacity=1.0, refill_rate=0.1, clock=clock)
        
        self.assertTrue(limiter.allow_request("user-1", 1.0))
        self.assertFalse(limiter.allow_request("user-1", 1.0))
        
        self.assertTrue(limiter.allow_request("user-2", 1.0))
        self.assertFalse(limiter.allow_request("user-2", 1.0))

if __name__ == "__main__":
    unittest.main()
