import unittest

# Import the functions to be tested from the loyalty_engine module
from src.loyalty_engine import classify_loyalty, determine_activity


class TestLoyaltyEngine(unittest.TestCase):
    """
    Unit tests for the loyalty classification and customer activity logic.
    Each test verifies that the functions return the expected output
    for specific input scenarios.
    """

    def test_platinum_customer_classification(self):
        # Customer spending >= 10000 should be classified as PLATINUM
        self.assertEqual(classify_loyalty(15000), "PLATINUM")

    def test_gold_customer_classification(self):
        # Customer spending between 5000 and 9999 should be GOLD
        self.assertEqual(classify_loyalty(7000), "GOLD")

    def test_silver_customer_classification(self):
        # Customer spending between 1000 and 4999 should be SILVER
        self.assertEqual(classify_loyalty(2000), "SILVER")

    def test_bronze_customer_classification(self):
        # Customer spending less than 1000 should be BRONZE
        self.assertEqual(classify_loyalty(500), "BRONZE")

    def test_active_customer_with_orders(self):
        # Customer with ACTIVE status and at least one order
        # should be considered an ACTIVE_CUSTOMER
        self.assertEqual(determine_activity("ACTIVE", 2), "ACTIVE_CUSTOMER")

    def test_active_customer_without_orders(self):
        # Customer with ACTIVE status but no orders
        # should be classified as INACTIVE_CUSTOMER
        self.assertEqual(determine_activity("ACTIVE", 0), "INACTIVE_CUSTOMER")

    def test_inactive_customer_status(self):
        # Any customer with status INACTIVE should always be
        # classified as INACTIVE_CUSTOMER regardless of orders
        self.assertEqual(determine_activity("INACTIVE", 5), "INACTIVE_CUSTOMER")


# Run the unit tests when this file is executed directly
if __name__ == "__main__":
    unittest.main()