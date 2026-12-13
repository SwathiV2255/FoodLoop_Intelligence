
import pandas as pd
from database.db import get_connection, create_tables

# Create tables if they do not exist
create_tables()

conn = get_connection()
cursor = conn.cursor()

# Clear previous test and imported records
cursor.execute("DELETE FROM surplus_food")
cursor.execute("DELETE FROM recipients")
cursor.execute("DELETE FROM donors")

# Reset automatic IDs
cursor.execute(
    "DELETE FROM sqlite_sequence WHERE name IN ('donors', 'recipients', 'surplus_food')"
)

conn.commit()

# Load CSV datasets
donors = pd.read_csv("data/donors.csv")
recipients = pd.read_csv("data/recipients.csv")
food = pd.read_csv("data/surplus_food.csv")

# Import donors first
donors.to_sql("donors", conn, if_exists="append", index=False)

# Import recipients
recipients.to_sql("recipients", conn, if_exists="append", index=False)

# Import food records
food.to_sql("surplus_food", conn, if_exists="append", index=False)

conn.close()

print("All CSV datasets imported successfully!")
print("10 donors, 10 recipients and 10 food records imported.")
