import { describe, it } from 'node:test';
import assert from 'node:assert/strict';
import { TokenBucketRateLimiter } from './ratelimiter.mjs';

class MockClock {
  constructor(startTime = 1000.0) {
    this.time = startTime;
  }
  now() {
    return this.time;
  }
  advance(seconds) {
    this.time += seconds;
  }
}

describe('TokenBucketRateLimiter', () => {
  it('should reject non-positive parameters', () => {
    assert.throws(() => {
      new TokenBucketRateLimiter(0, 1.0);
    }, /positive/);
    assert.throws(() => {
      new TokenBucketRateLimiter(10, -1.0);
    }, /positive/);
  });

  it('should start new buckets at full capacity', () => {
    const clock = new MockClock();
    const limiter = new TokenBucketRateLimiter(5.0, 1.0, () => clock.now());
    assert.equal(limiter.getTokens('user-1'), 5.0);
  });

  it('should consume tokens and reject when exhausted', () => {
    const clock = new MockClock();
    const limiter = new TokenBucketRateLimiter(3.0, 1.0, () => clock.now());

    assert.equal(limiter.allowRequest('user-1', 1.0), true);
    assert.equal(limiter.allowRequest('user-1', 1.0), true);
    assert.equal(limiter.allowRequest('user-1', 1.0), true);
    // 4th request must be rejected
    assert.equal(limiter.allowRequest('user-1', 1.0), false);
  });

  it('should refill tokens over elapsed time', () => {
    const clock = new MockClock();
    const limiter = new TokenBucketRateLimiter(2.0, 1.0, () => clock.now());

    assert.equal(limiter.allowRequest('user-1', 2.0), true);
    assert.equal(limiter.allowRequest('user-1', 1.0), false);

    // Advance 1 second -> 1 token refilled
    clock.advance(1.0);
    assert.equal(limiter.allowRequest('user-1', 1.0), true);
    assert.equal(limiter.allowRequest('user-1', 1.0), false);
  });

  it('should cap tokens at capacity after long idle time', () => {
    const clock = new MockClock();
    const limiter = new TokenBucketRateLimiter(5.0, 2.0, () => clock.now());

    clock.advance(100.0);
    assert.equal(limiter.getTokens('user-1'), 5.0);
  });

  it('should isolate distinct keys independently', () => {
    const clock = new MockClock();
    const limiter = new TokenBucketRateLimiter(1.0, 0.1, () => clock.now());

    // Exhaust user-1
    assert.equal(limiter.allowRequest('user-1', 1.0), true);
    assert.equal(limiter.allowRequest('user-1', 1.0), false);

    // user-2 should be unaffected
    assert.equal(limiter.allowRequest('user-2', 1.0), true);
    assert.equal(limiter.allowRequest('user-2', 1.0), false);
  });
});
