import { describe, it } from 'node:test';
import assert from 'node:assert/strict';
import { calculateTieredDiscount } from './discount.mjs';

describe('calculateTieredDiscount', () => {
  // The author only wrote these 3 happy-path tests:
  it('should give 20% discount for orders over 200', () => {
    assert.equal(calculateTieredDiscount(250.0), 200.0);
  });

  it('should give 10% discount for orders over 100', () => {
    assert.equal(calculateTieredDiscount(150.0), 135.0);
  });

  it('should give no discount for orders under 100', () => {
    assert.equal(calculateTieredDiscount(50.0), 50.0);
  });

  // TODO for Workshop: Use @verification-coach to discover missing edge cases:
  // 1. Boundary: exactly 100.0 and 200.0
  // 2. Negative numbers: should throw Error
  // 3. Rounding: floating point decimals rounded to 2 places
  // 4. Zero dollars
});
