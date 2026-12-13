
import pandas as pd

# Load the three datasets
donors = pd.read_csv("data/donors.csv")
recipients = pd.read_csv("data/recipients.csv")
food = pd.read_csv("data/surplus_food.csv")

# Display dataset information
print("DONOR DATA")
print(donors.shape)
print(donors.head())

print("\nRECIPIENT DATA")
print(recipients.shape)
print(recipients.head())

print("\nSURPLUS FOOD DATA")
print(food.shape)
print(food.head())

# Check missing values
print("\nMissing values:")
print("Donors:", donors.isnull().sum().sum())
print("Recipients:", recipients.isnull().sum().sum())
print("Surplus Food:", food.isnull().sum().sum())
