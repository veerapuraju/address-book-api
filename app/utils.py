'''
from geopy.distance import geodesic


def calculate_distance(lat1, lon1, lat2, lon2):
    return geodesic((lat1, lon1), (lat2, lon2)).km
'''


from geopy.distance import geodesic


def calculate_distance(lat1, lon1, lat2, lon2):
    """
    Returns distance in kilometers.
    """
    return geodesic((lat1, lon1), (lat2, lon2)).km