
from modules.distance_calculation import calculate_distance

# Fresh Bites Restaurant
donor_lat = 9.9312
donor_lon = 76.2673

# Helping Hands NGO
recipient_lat = 9.9816
recipient_lon = 76.2999

distance = calculate_distance(
    donor_lat,
    donor_lon,
    recipient_lat,
    recipient_lon
)

print("Donor: Fresh Bites Restaurant")
print("Recipient: Helping Hands NGO")
print("Distance:", distance, "km")
