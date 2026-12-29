
import unittest
from fee import calculate_fee
class TestFee(unittest.TestCase):

    def test_standard(self):
        self.assertEqual(calculate_fee("standard", 2), 200)
    def test_express(self):
        self.assertEqual(calculate_fee("express", 3), 600)
    def test_unknown_type(self):
        with self.assertRaises(ValueError):
            calculate_fee("fast", 2)
    def test_zero_quantity(self):
        with self.assertRaises(ValueError):
            calculate_fee("standard", 0)
if __name__ == "__main__":
    unittest.main()
