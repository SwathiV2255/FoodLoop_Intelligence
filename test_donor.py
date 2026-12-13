
from modules.donor_management import add_donor, get_all_donors

# Add a sample donor
add_donor(
    "Fresh Bites Restaurant",
    "Restaurant",
    "9876543210",
    "Kochi",
    9.9312,
    76.2673
)

# Retrieve all donors
donors = get_all_donors()

print("\nRegistered Donors:")

for donor in donors:
    print(dict(donor))
