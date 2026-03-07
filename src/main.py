import logging
import pandas as pd
import os

from loader import load_customers, load_orders
from validator import validate_customers, validate_orders
from order_processor import process_orders
from loyalty_engine import classify_loyalty, determine_activity

from reporter import (
    generate_customer_report,
    generate_summary,
    generate_monthly_revenue_report,
    generate_revenue_chart,
    generate_top_customers_report,
    generate_loyalty_chart,
)

# Ensure required folders exist
os.makedirs("../output", exist_ok=True)
os.makedirs("../logs", exist_ok=True)

logging.basicConfig(
    filename="../logs/analytics.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)


def main():

    logging.info("Starting Customer Analytics Pipeline")

    # Load datasets
    customers = load_customers("../data/customers.csv")
    orders = load_orders("../data/orders.csv")

    # Data validation
    customers = validate_customers(customers)
    orders = validate_orders(orders)

    # Process orders
    aggregation = process_orders(orders, customers)

    # Merge aggregation with customer data
    df = customers.merge(aggregation, on="customer_id", how="left")

    # Fill missing values
    df["total_orders"] = df["total_orders"].fillna(0).astype(int)
    df["total_spent"] = df["total_spent"].fillna(0)
    df["average_order_value"] = df["average_order_value"].fillna(0)

    # Loyalty classification
    df["loyalty_segment"] = df["total_spent"].apply(classify_loyalty)

    # Customer activity status
    df["customer_activity_status"] = df.apply(
        lambda x: determine_activity(x["status"], x["total_orders"]),
        axis=1,
    )

    # Generate reports
    generate_customer_report(
        df,
        "../output/customer_loyalty_report.csv"
    )

    generate_summary(
        df,
        "../output/analytics_summary.json"
    )

    # Monthly revenue report
    revenue_df = generate_monthly_revenue_report(
        orders,
        "../output/monthly_revenue_report.csv"
    )

    # Revenue chart
    generate_revenue_chart(
        revenue_df,
        "../output/revenue_chart.png"
    )

    # Top customers report
    generate_top_customers_report(
        df,
        "../output/top_customers.csv"
    )

    # Loyalty distribution chart
    generate_loyalty_chart(
        df,
        "../output/loyalty_distribution.png"
    )

    logging.info("Analytics pipeline completed successfully")


if __name__ == "__main__":
    main()