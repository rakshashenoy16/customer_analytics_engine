import logging
import pandas as pd

from loader import load_customers, load_orders
from order_processor import process_orders
from loyalty_engine import classify_loyalty, determine_activity
from reporter import generate_customer_report, generate_summary


logging.basicConfig(
    filename="../logs/analytics.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)


def main():

    customers = load_customers("../data/customers.csv")
    orders = load_orders("../data/orders.csv")

    aggregation = process_orders(orders, customers)

    df = customers.merge(aggregation, on="customer_id", how="left")

    df["total_orders"] = df["total_orders"].fillna(0).astype(int)
    df["total_spent"] = df["total_spent"].fillna(0)
    df["average_order_value"] = df["average_order_value"].fillna(0)

    df["loyalty_segment"] = df["total_spent"].apply(classify_loyalty)

    df["customer_activity_status"] = df.apply(
        lambda x: determine_activity(x["status"], x["total_orders"]),
        axis=1,
    )

    generate_customer_report(
        df,
        "../customer_loyalty_report.csv"
    )

    generate_summary(
        df,
        "../analytics_summary.json"
    )

    logging.info("Analytics pipeline completed")


if __name__ == "__main__":
    main()