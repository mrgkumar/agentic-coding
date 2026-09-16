class ShoppingCart:
    def __init__(self):
        self.items = []
        self.coupon_discount = 0.0

    def add_item(self, name: str, price: float, quantity: int = 1):
        """Add an item to the shopping cart."""
        raise NotImplementedError("TODO: Implement add_item in micro-step 1")

    def get_subtotal(self) -> float:
        """Calculate total price before discounts."""
        raise NotImplementedError("TODO: Implement get_subtotal in micro-step 1")

    def apply_coupon(self, code: str):
        """Apply a discount coupon (e.g. 'SAVE10' -> 10% discount)."""
        raise NotImplementedError("TODO: Implement apply_coupon in micro-step 3")

    def get_total(self) -> float:
        """Calculate final price after coupon discount."""
        raise NotImplementedError("TODO: Implement get_total in micro-step 3")
