import unittest
import pandas as pd

from src.order_processor import process_orders


class TestOrderProcessor(unittest.TestCase):

    def test_customer_order_aggregation(self):

        orders = pd.DataFrame({
            "order_id": [1],
            "customer_id": [101],
            "order_date": ["2024-05-10"],
            "order_amount": [500],
            "order_status": ["DELIVERED"]
        })

        customers = pd.DataFrame({
            "customer_id": [101]
        })

        result = process_orders(orders, customers)

        self.assertEqual(result.iloc[0]["total_orders"], 1)

    def test_invalid_order_date_ignored(self):

        orders = pd.DataFrame({
            "order_id": [1],
            "customer_id": [101],
            "order_date": ["invalid"],
            "order_amount": [500],
            "order_status": ["DELIVERED"]
        })

        customers = pd.DataFrame({"customer_id": [101]})

        result = process_orders(orders, customers)

        self.assertEqual(len(result), 0)

    def test_negative_order_amount_ignored(self):

        orders = pd.DataFrame({
            "order_id": [1],
            "customer_id": [101],
            "order_date": ["2024-05-10"],
            "order_amount": [-200],
            "order_status": ["DELIVERED"]
        })

        customers = pd.DataFrame({"customer_id": [101]})

        result = process_orders(orders, customers)

        self.assertEqual(len(result), 0)


if __name__ == "__main__":
    unittest.main()