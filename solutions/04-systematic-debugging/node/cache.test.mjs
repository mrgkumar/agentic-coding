import { describe, it } from 'node:test';
import assert from 'node:assert/strict';
import { TTLCache } from './cache.mjs';

class MockClock {
  constructor(startTime = 100.0) {
    this.time = startTime;
  }
  now() {
    return this.time;
  }
  advance(seconds) {
    this.time += seconds;
  }
}

describe('TTLCache - Solution', () => {
  it('should set and get basic keys', () => {
    const clock = new MockClock(100.0);
    const cache = new TTLCache(10.0, () => clock.now());
    cache.set('user', 'alice');
    assert.equal(cache.get('user'), 'alice');
  });

  it('should return undefined for missing key', () => {
    const cache = new TTLCache();
    assert.equal(cache.get('nonexistent'), undefined);
  });

  it('should evict expired entries', () => {
    const clock = new MockClock(100.0);
    const cache = new TTLCache(5.0, () => clock.now());

    cache.set('session', 'user_123', 2.0);

    clock.advance(1.0);
    assert.equal(cache.get('session'), 'user_123');

    // Advance 1.5 more (total 2.5 elapsed -> expired!)
    clock.advance(1.5);
    // Should be evicted
    assert.equal(cache.get('session'), undefined);
  });
});
