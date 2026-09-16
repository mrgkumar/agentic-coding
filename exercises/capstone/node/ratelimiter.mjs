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

  allowRequest(key, tokens = 1.0) {
    throw new Error('Implement during Capstone Stage 3 with @implementation-coach');
  }

  getTokens(key) {
    throw new Error('Implement during Capstone Stage 3 with @implementation-coach');
  }
}
