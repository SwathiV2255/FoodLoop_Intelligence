
from database.db import get_connection
from modules.allocation import optimize_allocation

conn = get_connection()

# Get food records along with donor coordinates
food_rows = conn.execute("""
    SELECT
        f.*,
        d.latitude AS donor_latitude,
        d.longitude AS donor_longitude
    FROM surplus_food f
    JOIN donors d ON f.donor_id = d.donor_id
""").fetchall()

# Get recipient records
recipient_rows = conn.execute("""
    SELECT * FROM recipients
""").fetchall()

# Convert database rows into dictionaries
food_records = [dict(row) for row in food_rows]
recipients = [dict(row) for row in recipient_rows]

conn.close()

# Use temporary future deadlines for testing.
# The actual database is not modified.
for food in food_records:
    food["collection_deadline"] = "2026-12-21 18:00"

# Run OR-Tools optimization
result = optimize_allocation(food_records, recipients)

print("\n========== FOOD ALLOCATION RESULTS ==========")

print("\nAllocated Food:")

for allocation in result["allocations"]:
    print(
        f"Food: {allocation['food_name']} | "
        f"Quantity: {allocation['quantity_kg']} kg | "
        f"Recipient: {allocation['recipient_name']} | "
        f"Distance: {allocation['distance_km']} km"
    )

print("\nUnallocated Food:")

for food in result["unallocated_food"]:
    print(food["food_name"], "-", food["quantity_kg"], "kg")

print("\n========== SUMMARY ==========")

print("Total Allocated:", result["total_allocated_kg"], "kg")
print("Total Distance:", result["total_distance_km"], "km")
print("Number of Allocations:", len(result["allocations"]))
print("Number of Unallocated Items:", len(result["unallocated_food"]))
