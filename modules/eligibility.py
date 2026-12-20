
from datetime import datetime


def check_eligibility(food, recipient):
    """
    Check whether a recipient is eligible to receive a food item.
    """

    reasons = []

    # 1. Check food availability
    if food["food_status"] != "Available":
        reasons.append("Food is not available")

    # 2. Check food category compatibility
    if food["category"].strip().lower() != recipient["required_category"].strip().lower():
        reasons.append("Food category does not match recipient requirement")

    # 3. Check recipient capacity
    if food["quantity_kg"] > recipient["capacity_kg"]:
        reasons.append("Food quantity exceeds recipient capacity")

    # 4. Check collection deadline
    deadline = datetime.strptime(
        food["collection_deadline"],
        "%Y-%m-%d %H:%M"
    )

    if deadline <= datetime.now():
        reasons.append("Food collection deadline has expired")

    # Return eligibility result
    return {
        "eligible": len(reasons) == 0,
        "reasons": reasons
    }
