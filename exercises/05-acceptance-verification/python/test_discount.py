import unittest
try:
    from .discount import calculate_tiered_discount
except (ImportError, ValueError):
    from discount import calculate_tiered_discount

class TestTieredDiscount(unittest.TestCase):
    # The author only wrote these 3 happy-path tests:
    def test_over_200_gets_20_percent_discount(self):
        self.assertEqual(calculate_tiered_discount(250.0), 200.0)

    def test_over_100_gets_10_percent_discount(self):
        self.assertEqual(calculate_tiered_discount(150.0), 135.0)

    def test_under_100_gets_no_discount(self):
        self.assertEqual(calculate_tiered_discount(50.0), 50.0)

    # TODO for Workshop: Use @verification-coach to identify missing edge cases:
    # 1. Exactly $100.00 and $200.00 (threshold boundary)
    # 2. Negative numbers (should raise ValueError)
    # 3. Floating-point cent rounding (e.g. 99.99 with discount)
    # 4. Zero dollars (should return 0.0)

if __name__ == "__main__":
    unittest.main()
