
from database.db import get_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
    SELECT
        food_status,
        COUNT(*) AS total_items,
        SUM(quantity_kg) AS total_quantity
    FROM surplus_food
    GROUP BY food_status
""")

results = cursor.fetchall()

print("FOOD STATUS SUMMARY\n")

for item in results:
    print(
        f"Status: {item['food_status']} | "
        f"Items: {item['total_items']} | "
        f"Quantity: {item['total_quantity']} kg"
    )

conn.close()
