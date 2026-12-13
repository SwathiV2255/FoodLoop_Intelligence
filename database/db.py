
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "foodloop.db"

def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    # Donor table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS donors (
            donor_id INTEGER PRIMARY KEY AUTOINCREMENT,
            donor_name TEXT NOT NULL,
            donor_type TEXT,
            contact TEXT,
            location TEXT,
            latitude REAL,
            longitude REAL
        )
    """)

    # Recipient table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS recipients (
            recipient_id INTEGER PRIMARY KEY AUTOINCREMENT,
            recipient_name TEXT NOT NULL,
            recipient_type TEXT,
            required_category TEXT,
            capacity_kg REAL,
            location TEXT,
            latitude REAL,
            longitude REAL,
            availability TEXT
        )
    """)

    # Surplus food table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS surplus_food (
            food_id INTEGER PRIMARY KEY AUTOINCREMENT,
            donor_id INTEGER,
            food_name TEXT NOT NULL,
            category TEXT,
            quantity_kg REAL,
            collection_deadline TEXT,
            handling_requirements TEXT,
            food_status TEXT DEFAULT 'Available',
            FOREIGN KEY (donor_id) REFERENCES donors(donor_id)
        )
    """)

    conn.commit()
    conn.close()

    print("Database tables created successfully!")
