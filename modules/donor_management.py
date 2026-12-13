
from database.db import get_connection


def add_donor(donor_name, donor_type, contact, location, latitude, longitude):
    if not donor_name.strip():
        print("Error: Donor name cannot be empty!")
        return
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO donors (
            donor_name, donor_type, contact,
            location, latitude, longitude
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        donor_name, donor_type, contact,
        location, latitude, longitude
    ))

    conn.commit()
    conn.close()

    print(f"Donor '{donor_name}' added successfully!")


def get_all_donors():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM donors")
    donors = cursor.fetchall()

    conn.close()

    return donors
