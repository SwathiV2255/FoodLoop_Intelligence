
import math


def calculate_distance(lat1, lon1, lat2, lon2):
    """
    Calculate the distance between two geographical
    coordinates using the Haversine formula.

    Returns distance in kilometres.
    """

    # Convert degrees into radians
    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    # Difference between coordinates
    dlat = lat2 - lat1
    dlon = lon2 - lon1

    # Haversine formula
    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1) * math.cos(lat2)
        * math.sin(dlon / 2) ** 2
    )

    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    # Earth's approximate radius in kilometres
    earth_radius = 6371

    distance = earth_radius * c

    return round(distance, 2)
