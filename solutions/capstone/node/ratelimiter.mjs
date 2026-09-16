/**
 * In-memory Token Bucket Rate Limiter.
 * - capacity: maximum burst token count
 * - refillRate: tokens added per second
 * - clock: function returning current timestamp in seconds (injectable for testing)
 */
export class TokenBucketRateLimiter {
  constructor(capacity, refillRate, clock = () => Date.now() / 1000) {
    if (capacity <= 0 || refillRate <= 0) {
      throw new Error('Capacity and refillRate must be positive numbers.');
    }
    this.capacity = Number(capacity);
    this.refillRate = Number(refillRate);
    this.clock = clock;
    this.buckets = new Map();
  }

  _refill(key, now) {
    if (!this.buckets.has(key)) {
      this.buckets.set(key, {
        tokens: this.capacity,
        lastRefill: now,
      });
      return;
    }

    const bucket = this.buckets.get(key);
    const elapsed = now - bucket.lastRefill;
    if (elapsed > 0) {
      const addedTokens = elapsed * this.refillRate;
      bucket.tokens = Math.min(this.capacity, bucket.tokens + addedTokens);
      bucket.lastRefill = now;
    }
  }

  allowRequest(key, tokens = 1.0) {
    if (tokens <= 0) {
      return true;
    }
    if (tokens > this.capacity) {
      return false;
    }

    const now = this.clock();
    this._refill(key, now);

    const bucket = this.buckets.get(key);
    if (bucket.tokens >= tokens) {
      bucket.tokens -= tokens;
      return true;
    }
    return false;
  }

  getTokens(key) {
    const now = this.clock();
    this._refill(key, now);
    return this.buckets.get(key).tokens;
  }
}
