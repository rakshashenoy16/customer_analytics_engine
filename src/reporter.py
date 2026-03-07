import json
import pandas as pd
import matplotlib.pyplot as plt


def generate_customer_report(df, path):
    """
    Generates the main customer loyalty report.
    """

    report = df[
        [
            "customer_id",
            "customer_name",
            "total_orders",
            "total_spent",
            "average_order_value",
            "loyalty_segment",
            "customer_activity_status",
        ]
    ]

    report.to_csv(path, index=False)


def generate_summary(df, path):
    """
    Generates analytics summary JSON.
    """

    summary = {
        "total_customers": int(len(df)),
        "active_customers": int(
            (df["customer_activity_status"] == "ACTIVE_CUSTOMER").sum()
        ),
        "inactive_customers": int(
            (df["customer_activity_status"] == "INACTIVE_CUSTOMER").sum()
        ),
        "platinum_customers": int((df["loyalty_segment"] == "PLATINUM").sum()),
        "gold_customers": int((df["loyalty_segment"] == "GOLD").sum()),
        "silver_customers": int((df["loyalty_segment"] == "SILVER").sum()),
        "bronze_customers": int((df["loyalty_segment"] == "BRONZE").sum()),
        "total_revenue": float(df["total_spent"].sum()),
    }

    with open(path, "w") as f:
        json.dump(summary, f, indent=4)


def generate_monthly_revenue_report(orders, output_path):
    """
    Generates monthly revenue CSV.
    """

    orders["order_date"] = pd.to_datetime(orders["order_date"], errors="coerce")

    revenue = (
        orders[orders["order_status"] == "DELIVERED"]
        .groupby(orders["order_date"].dt.to_period("M"))["order_amount"]
        .sum()
        .reset_index()
    )

    revenue.columns = ["month", "revenue"]

    revenue.to_csv(output_path, index=False)

    return revenue


def generate_revenue_chart(revenue_df, chart_path):
    """
    Creates monthly revenue visualization.
    """

    plt.figure()

    plt.plot(
        revenue_df["month"].astype(str),
        revenue_df["revenue"],
        marker="o"
    )

    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.savefig(chart_path)

    plt.close()


def generate_top_customers_report(df, output_path, top_n=5):
    """
    Generates Top N customers by spending.
    """

    top_customers = df.sort_values(
        by="total_spent",
        ascending=False
    ).head(top_n)

    top_customers[
        [
            "customer_id",
            "customer_name",
            "total_spent",
            "total_orders",
            "loyalty_segment",
        ]
    ].to_csv(output_path, index=False)


def generate_loyalty_chart(df, chart_path):
    """
    Creates a bar chart showing distribution of loyalty segments.
    """

    loyalty_counts = df["loyalty_segment"].value_counts()

    plt.figure()

    loyalty_counts.plot(kind="bar")

    plt.title("Customer Loyalty Distribution")
    plt.xlabel("Loyalty Segment")
    plt.ylabel("Number of Customers")

    plt.tight_layout()
    plt.savefig(chart_path)

    plt.close()