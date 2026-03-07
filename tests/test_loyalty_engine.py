import unittest

from src.loyalty_engine import classify_loyalty, determine_activity


class TestLoyaltyEngine(unittest.TestCase):

    def test_platinum_customer_classification(self):
        self.assertEqual(classify_loyalty(15000), "PLATINUM")

    def test_gold_customer_classification(self):
        self.assertEqual(classify_loyalty(7000), "GOLD")

    def test_silver_customer_classification(self):
        self.assertEqual(classify_loyalty(2000), "SILVER")

    def test_bronze_customer_classification(self):
        self.assertEqual(classify_loyalty(500), "BRONZE")

    def test_active_customer_with_orders(self):
        self.assertEqual(determine_activity("ACTIVE", 2), "ACTIVE_CUSTOMER")

    def test_active_customer_without_orders(self):
        self.assertEqual(determine_activity("ACTIVE", 0), "INACTIVE_CUSTOMER")

    def test_inactive_customer_status(self):
        self.assertEqual(determine_activity("INACTIVE", 5), "INACTIVE_CUSTOMER")


if __name__ == "__main__":
    unittest.main()