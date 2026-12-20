
from database.db import get_connection
from modules.eligibility import check_eligibility

# Connect to the existing database
conn = get_connection()

# Get one food record
food = conn.execute(
    "SELECT * FROM surplus_food WHERE food_id = 1"
).fetchone()

# Get a recipient who requires the same food category
recipient = conn.execute(
    """
    SELECT * FROM recipients
    WHERE required_category = ?
    LIMIT 1
    """,
    (food["category"],)
).fetchone()

if food and recipient:
    food_data = dict(food)
    recipient_data = dict(recipient)

    print("FOOD:", food_data["food_name"])
    print("RECIPIENT:", recipient_data["recipient_name"])

    # Test the actual database record
    result = check_eligibility(food_data, recipient_data)
    print("\nActual database result:")
    print(result)

    # Test with a future collection deadline
    food_data["collection_deadline"] = "2026-12-21 18:00"

    result = check_eligibility(food_data, recipient_data)
    print("\nTest with future deadline:")
    print(result)

else:
    print("Food or matching recipient not found.")

conn.close()
