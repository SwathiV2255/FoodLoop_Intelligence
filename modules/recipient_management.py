
from database.db import get_connection


def add_recipient(
    recipient_name,
    recipient_type,
    required_category,
    capacity_kg,
    location,
    latitude,
    longitude,
    availability
):
    if not recipient_name.strip():
        print("Error: Recipient name cannot be empty!")
        return

    if capacity_kg <= 0:
        print("Error: Recipient capacity must be greater than zero!")
        return
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO recipients (
            recipient_name,
            recipient_type,
            required_category,
            capacity_kg,
            location,
            latitude,
            longitude,
            availability
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        recipient_name,
        recipient_type,
        required_category,
        capacity_kg,
        location,
        latitude,
        longitude,
        availability
    ))

    conn.commit()
    conn.close()

    print(f"Recipient '{recipient_name}' added successfully!")


def get_all_recipients():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM recipients")
    recipients = cursor.fetchall()

    conn.close()

    return recipients
