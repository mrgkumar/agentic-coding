import unittest
try:
    from .cart import ShoppingCart
except (ImportError, ValueError):
    from cart import ShoppingCart

class TestShoppingCartSolution(unittest.TestCase):
    def test_calculate_subtotal(self):
        cart = ShoppingCart()
        cart.add_item("Book", 15.0, 2)
        cart.add_item("Pen", 2.5, 4)
        self.assertEqual(cart.get_subtotal(), 40.0)

    def test_reject_negative_price(self):
        cart = ShoppingCart()
        with self.assertRaises(ValueError):
            cart.add_item("Broken Item", -10.0, 1)

    def test_reject_zero_or_negative_quantity(self):
        cart = ShoppingCart()
        with self.assertRaises(ValueError):
            cart.add_item("Ghost Item", 10.0, 0)
        with self.assertRaises(ValueError):
            cart.add_item("Negative Item", 10.0, -2)

    def test_apply_percentage_coupon(self):
        cart = ShoppingCart()
        cart.add_item("Headphones", 100.0, 1)
        cart.apply_coupon("SAVE10")
        self.assertEqual(cart.get_total(), 90.0)

    def test_invalid_coupon_raises_error(self):
        cart = ShoppingCart()
        cart.add_item("Headphones", 100.0, 1)
        with self.assertRaises(ValueError):
            cart.apply_coupon("INVALID_CODE")

if __name__ == "__main__":
    unittest.main()
