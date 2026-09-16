const VALID_COUPONS = {
  SAVE10: 0.10,
  SAVE20: 0.20,
};

export class ShoppingCart {
  constructor() {
    this.items = [];
    this.couponDiscount = 0.0;
  }

  addItem(name, price, quantity = 1) {
    if (price < 0) {
      throw new Error('Price cannot be negative');
    }
    if (quantity <= 0) {
      throw new Error('Quantity must be positive');
    }
    this.items.push({ name, price: Number(price), quantity: Number(quantity) });
  }

  getSubtotal() {
    return this.items.reduce((sum, item) => sum + item.price * item.quantity, 0);
  }

  applyCoupon(code) {
    if (!(code in VALID_COUPONS)) {
      throw new Error(`Invalid coupon: ${code}`);
    }
    this.couponDiscount = VALID_COUPONS[code];
  }

  getTotal() {
    const subtotal = this.getSubtotal();
    return Math.round(subtotal * (1.0 - this.couponDiscount) * 100) / 100;
  }
}
