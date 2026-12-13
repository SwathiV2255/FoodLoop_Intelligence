
from modules.inventory_management import add_food, get_all_food

# Add a sample surplus food item
add_food(
    1,
    "Vegetable Rice",
    "Cooked Food",
    20,
    "2026-12-14 18:00",
    "Keep refrigerated"
)

# Retrieve all food items
food_items = get_all_food()

print("\nRegistered Surplus Food:")

for food in food_items:
    print(dict(food))
