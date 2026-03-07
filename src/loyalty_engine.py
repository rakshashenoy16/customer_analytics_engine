def classify_loyalty(total_spent):
    """
    Classifies customers into loyalty segments based on total spending.
    Higher spending customers belong to higher loyalty tiers.
    """

    # Customers who spent 10,000 or more are considered top-tier
    if total_spent >= 10000:
        return "PLATINUM"

    # Customers who spent between 5,000 and 9,999
    elif total_spent >= 5000:
        return "GOLD"

    # Customers who spent between 1,000 and 4,999
    elif total_spent >= 1000:
        return "SILVER"

    # Customers who spent less than 1,000
    else:
        return "BRONZE"


def determine_activity(status, total_orders):
    """
    Determines whether a customer is active or inactive
    based on account status and order activity.
    """

    # If customer account status is explicitly marked INACTIVE
    if status == "INACTIVE":
        return "INACTIVE_CUSTOMER"

    # If account is ACTIVE but the customer has never placed an order
    # they are still considered inactive in terms of engagement
    if status == "ACTIVE" and total_orders == 0:
        return "INACTIVE_CUSTOMER"

    # Otherwise customer is active and has made at least one order
    return "ACTIVE_CUSTOMER"