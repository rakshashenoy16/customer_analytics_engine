def classify_loyalty(total_spent):

    if total_spent >= 10000:
        return "PLATINUM"
    elif total_spent >= 5000:
        return "GOLD"
    elif total_spent >= 1000:
        return "SILVER"
    else:
        return "BRONZE"


def determine_activity(status, total_orders):

    if status == "INACTIVE":
        return "INACTIVE_CUSTOMER"

    if status == "ACTIVE" and total_orders == 0:
        return "INACTIVE_CUSTOMER"

    return "ACTIVE_CUSTOMER"