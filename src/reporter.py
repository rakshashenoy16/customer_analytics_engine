import json


def generate_customer_report(df, path):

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

    summary = {
        "total_customers": int(len(df)),
        "active_customers": int((df["customer_activity_status"] == "ACTIVE_CUSTOMER").sum()),
        "inactive_customers": int((df["customer_activity_status"] == "INACTIVE_CUSTOMER").sum()),
        "platinum_customers": int((df["loyalty_segment"] == "PLATINUM").sum()),
        "gold_customers": int((df["loyalty_segment"] == "GOLD").sum()),
        "silver_customers": int((df["loyalty_segment"] == "SILVER").sum()),
        "bronze_customers": int((df["loyalty_segment"] == "BRONZE").sum()),
        "total_revenue": float(df["total_spent"].sum()),
    }

    with open(path, "w") as f:
        json.dump(summary, f, indent=4)