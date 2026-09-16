export class ShoppingCart {
  constructor() {
    this.items = [];
    this.couponDiscount = 0.0;
  }

  addItem(name, price, quantity = 1) {
    throw new Error('TODO: Implement addItem in micro-step 1');
  }

  getSubtotal() {
    throw new Error('TODO: Implement getSubtotal in micro-step 1');
  }

  applyCoupon(code) {
    throw new Error('TODO: Implement applyCoupon in micro-step 3');
  }

  getTotal() {
    throw new Error('TODO: Implement getTotal in micro-step 3');
  }
}
