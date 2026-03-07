import pandas as pd
import logging


def process_orders(orders, customers):
    """
    Processes order data to compute customer-level metrics such as:
    - total number of delivered orders
    - total spending
    - average order value
    """

    # Convert order_date column to datetime format
    # Any invalid date values will be converted to NaT (Not a Time)
    orders["order_date"] = pd.to_datetime(
        orders["order_date"], errors="coerce"
    )

    # Remove rows where the date conversion failed
    orders = orders.dropna(subset=["order_date"])

    # Filter orders only for May 2024
    # This restricts analytics to a specific reporting period
    orders = orders[
        (orders["order_date"].dt.month == 5)
        & (orders["order_date"].dt.year == 2024)
    ]

    # Remove orders with negative amounts (invalid transactions)
    orders = orders[orders["order_amount"] >= 0]

    # Consider only orders that were successfully delivered
    delivered_orders = orders[orders["order_status"] == "DELIVERED"]

    # Get the set of valid customer IDs from the customer dataset
    valid_customers = set(customers["customer_id"])

    # Log warnings for any orders that reference unknown customer IDs
    for cid in delivered_orders["customer_id"]:
        if cid not in valid_customers:
            logging.warning(f"Unknown customer ID: {cid}")

    # Keep only orders that belong to valid customers
    delivered_orders = delivered_orders[
        delivered_orders["customer_id"].isin(valid_customers)
    ]

    # Aggregate order data at the customer level
    
    agg = delivered_orders.groupby("customer_id").agg(
        total_orders=("order_id", "count"),
        total_spent=("order_amount", "sum")
    ).reset_index()

    # Calculate the average order value per customer
    agg["average_order_value"] = (
        agg["total_spent"] / agg["total_orders"]
    )

    # Return the aggregated dataframe
    return agg