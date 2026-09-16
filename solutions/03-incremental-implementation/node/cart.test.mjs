import { describe, it } from 'node:test';
import assert from 'node:assert/strict';
import { ShoppingCart } from './cart.mjs';

describe('ShoppingCart - Solution', () => {
  it('should calculate subtotal correctly', () => {
    const cart = new ShoppingCart();
    cart.addItem('Book', 15.0, 2);
    cart.addItem('Pen', 2.5, 4);
    assert.equal(cart.getSubtotal(), 40.0);
  });

  it('should reject negative prices', () => {
    const cart = new ShoppingCart();
    assert.throws(() => {
      cart.addItem('Broken Item', -10.0, 1);
    }, /Price cannot be negative/);
  });

  it('should reject zero or negative quantities', () => {
    const cart = new ShoppingCart();
    assert.throws(() => {
      cart.addItem('Ghost Item', 10.0, 0);
    }, /Quantity must be positive/);
    assert.throws(() => {
      cart.addItem('Negative Item', 10.0, -2);
    }, /Quantity must be positive/);
  });

  it('should apply percentage coupon', () => {
    const cart = new ShoppingCart();
    cart.addItem('Headphones', 100.0, 1);
    cart.applyCoupon('SAVE10');
    assert.equal(cart.getTotal(), 90.0);
  });

  it('should throw error on invalid coupon', () => {
    const cart = new ShoppingCart();
    cart.addItem('Headphones', 100.0, 1);
    assert.throws(() => {
      cart.applyCoupon('INVALID_CODE');
    }, /Invalid coupon/);
  });
});
