class ShoppingCart:
    VALID_COUPONS = {
        "SAVE10": 0.10,
        "SAVE20": 0.20
    }

    def __init__(self):
        self.items = []
        self.coupon_discount = 0.0

    def add_item(self, name: str, price: float, quantity: int = 1):
        if price < 0:
            raise ValueError("Price cannot be negative")
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        self.items.append({"name": name, "price": float(price), "quantity": int(quantity)})

    def get_subtotal(self) -> float:
        return sum(item["price"] * item["quantity"] for item in self.items)

    def apply_coupon(self, code: str):
        if code not in self.VALID_COUPONS:
            raise ValueError(f"Invalid coupon code: {code}")
        self.coupon_discount = self.VALID_COUPONS[code]

    def get_total(self) -> float:
        subtotal = self.get_subtotal()
        return round(subtotal * (1.0 - self.coupon_discount), 2)
