/**
 * Production-grade Tiered Discount Calculator:
 * - Over or equal to $200: 20% discount
 * - Over or equal to $100: 10% discount
 * - Under $100: No discount
 * - Boundary and edge case handling:
 *   * Negative subtotal throws Error
 *   * Zero subtotal returns 0
 *   * Result rounded to 2 decimal places
 */
export function calculateTieredDiscount(subtotal) {
  const amount = Number(subtotal);
  if (amount < 0) {
    throw new Error(`Subtotal cannot be negative: ${subtotal}`);
  }
  if (amount === 0) {
    return 0.0;
  }

  let discounted;
  if (amount >= 200.0) {
    discounted = amount * 0.8;
  } else if (amount >= 100.0) {
    discounted = amount * 0.9;
  } else {
    discounted = amount;
  }

  return Math.round(discounted * 100) / 100;
}
