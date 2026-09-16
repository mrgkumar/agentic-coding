import unittest
try:
    from .discount import calculate_tiered_discount
except (ImportError, ValueError):
    from discount import calculate_tiered_discount

class TestTieredDiscountVerified(unittest.TestCase):
    # Happy path tests
    def test_over_200_gets_20_percent_discount(self):
        self.assertEqual(calculate_tiered_discount(250.0), 200.0)

    def test_over_100_gets_10_percent_discount(self):
        self.assertEqual(calculate_tiered_discount(150.0), 135.0)

    def test_under_100_gets_no_discount(self):
        self.assertEqual(calculate_tiered_discount(50.0), 50.0)

    # Edge cases discovered by @verification-coach
    def test_exact_threshold_boundaries(self):
        self.assertEqual(calculate_tiered_discount(100.0), 90.0)
        self.assertEqual(calculate_tiered_discount(200.0), 160.0)

    def test_zero_dollars_returns_zero(self):
        self.assertEqual(calculate_tiered_discount(0.0), 0.0)

    def test_negative_subtotal_raises_error(self):
        with self.assertRaises(ValueError):
            calculate_tiered_discount(-10.0)

    def test_floating_point_rounding(self):
        # 99.99 * 0.9 = 89.991 -> should round to 89.99
        self.assertEqual(calculate_tiered_discount(199.99), 179.99)

if __name__ == "__main__":
    unittest.main()
