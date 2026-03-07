import pandas as pd
import logging


def process_orders(orders, customers):

    orders["order_date"] = pd.to_datetime(
        orders["order_date"], errors="coerce"
    )

    orders = orders.dropna(subset=["order_date"])

    orders = orders[
        (orders["order_date"].dt.month == 5)
        & (orders["order_date"].dt.year == 2024)
    ]

    orders = orders[orders["order_amount"] >= 0]

    delivered_orders = orders[orders["order_status"] == "DELIVERED"]

    valid_customers = set(customers["customer_id"])

    for cid in delivered_orders["customer_id"]:
        if cid not in valid_customers:
            logging.warning(f"Unknown customer ID: {cid}")

    delivered_orders = delivered_orders[
        delivered_orders["customer_id"].isin(valid_customers)
    ]

    agg = delivered_orders.groupby("customer_id").agg(
        total_orders=("order_id", "count"),
        total_spent=("order_amount", "sum")
    ).reset_index()

    agg["average_order_value"] = (
        agg["total_spent"] / agg["total_orders"]
    )

    return agg