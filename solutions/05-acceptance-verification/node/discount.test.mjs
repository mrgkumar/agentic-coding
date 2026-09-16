import { describe, it } from 'node:test';
import assert from 'node:assert/strict';
import { calculateTieredDiscount } from './discount.mjs';

describe('calculateTieredDiscount - Verified', () => {
  it('should give 20% discount for orders over 200', () => {
    assert.equal(calculateTieredDiscount(250.0), 200.0);
  });

  it('should give 10% discount for orders over 100', () => {
    assert.equal(calculateTieredDiscount(150.0), 135.0);
  });

  it('should give no discount for orders under 100', () => {
    assert.equal(calculateTieredDiscount(50.0), 50.0);
  });

  // Verified edge cases:
  it('should apply tier discount at exact boundary limits', () => {
    assert.equal(calculateTieredDiscount(100.0), 90.0);
    assert.equal(calculateTieredDiscount(200.0), 160.0);
  });

  it('should return 0 for zero dollars', () => {
    assert.equal(calculateTieredDiscount(0.0), 0.0);
  });

  it('should throw error for negative numbers', () => {
    assert.throws(() => {
      calculateTieredDiscount(-10.0);
    }, /Subtotal cannot be negative/);
  });

  it('should round cents cleanly to 2 decimal places', () => {
    assert.equal(calculateTieredDiscount(199.99), 179.99);
  });
});
