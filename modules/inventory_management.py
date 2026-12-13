
from database.db import get_connection


def add_food(
    donor_id,
    food_name,
    category,
    quantity_kg,
    collection_deadline,
    handling_requirements
):
    if quantity_kg <= 0:
        print("Error: Food quantity must be greater than zero!")
        return
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO surplus_food (
            donor_id,
            food_name,
            category,
            quantity_kg,
            collection_deadline,
            handling_requirements
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        donor_id,
        food_name,
        category,
        quantity_kg,
        collection_deadline,
        handling_requirements
    ))

    conn.commit()
    conn.close()

    print(f"Food '{food_name}' added successfully!")


def get_all_food():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM surplus_food")
    food_items = cursor.fetchall()

    conn.close()

    return food_items
