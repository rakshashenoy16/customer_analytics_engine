import logging


def validate_customers(customers):

    if customers["customer_id"].duplicated().any():
        logging.warning("Duplicate customer IDs detected")

    if customers["email"].isnull().any():
        logging.warning("Missing email addresses detected")

    return customers


def validate_orders(orders):

    invalid_amounts = orders[orders["order_amount"] < 0]

    if not invalid_amounts.empty:
        logging.warning("Negative order amounts detected")

    return orders