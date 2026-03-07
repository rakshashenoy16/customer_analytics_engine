import unittest
import pandas as pd

# Import the function to be tested
from src.order_processor import process_orders


class TestOrderProcessor(unittest.TestCase):
    """
    Unit tests for the order processing module.
    These tests verify that order data is correctly cleaned,
    filtered, and aggregated at the customer level.
    """

    def test_customer_order_aggregation(self):
        # Create a sample order dataset with one valid delivered order
        orders = pd.DataFrame({
            "order_id": [1],
            "customer_id": [101],
            "order_date": ["2024-05-10"],
            "order_amount": [500],
            "order_status": ["DELIVERED"]
        })

        # Create a matching customer dataset
        customers = pd.DataFrame({
            "customer_id": [101]
        })

        # Run the order processing function
        result = process_orders(orders, customers)

        # Verify that the aggregation correctly counts one order
        self.assertEqual(result.iloc[0]["total_orders"], 1)

    def test_invalid_order_date_ignored(self):
        # Create an order with an invalid date format
        orders = pd.DataFrame({
            "order_id": [1],
            "customer_id": [101],
            "order_date": ["invalid"],
            "order_amount": [500],
            "order_status": ["DELIVERED"]
        })

        # Customer dataset
        customers = pd.DataFrame({"customer_id": [101]})

        # Process the orders
        result = process_orders(orders, customers)

        # Since the date is invalid, it should be removed during cleaning
        # Therefore, the result should contain zero rows
        self.assertEqual(len(result), 0)

    def test_negative_order_amount_ignored(self):
        # Create an order with a negative amount (invalid transaction)
        orders = pd.DataFrame({
            "order_id": [1],
            "customer_id": [101],
            "order_date": ["2024-05-10"],
            "order_amount": [-200],
            "order_status": ["DELIVERED"]
        })

        # Customer dataset
        customers = pd.DataFrame({"customer_id": [101]})

        # Process the orders
        result = process_orders(orders, customers)

        # Negative order amounts should be filtered out
        # Therefore, no valid orders should remain
        self.assertEqual(len(result), 0)


# Run the tests if the file is executed directly
if __name__ == "__main__":
    unittest.main()