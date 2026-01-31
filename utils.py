"""
Utility functions for the Address Book application.
"""

import math
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)


def calculate_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Calculate the distance between two points on Earth using the Haversine formula.
    
    Args:
        lat1, lon1: Latitude and longitude of first point
        lat2, lon2: Latitude and longitude of second point
    
    Returns:
        Distance in kilometers
    """
    # Convert to radians
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    
    # Haversine formula
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a))
    
    # Earth's radius in kilometers
    earth_radius = 6371
    
    return c * earth_radius


def find_nearby_addresses(addresses: List[Dict[str, Any]], 
                         center_lat: float, center_lon: float, 
                         max_distance_km: float) -> List[Dict[str, Any]]:
    """
    Filter addresses within a specified distance from a center point.
    
    Args:
        addresses: List of address dictionaries
        center_lat, center_lon: Center coordinates
        max_distance_km: Maximum distance in kilometers
    
    Returns:
        List of addresses within the specified distance
    """
    nearby = []
    
    for address in addresses:
        distance = calculate_distance(
            center_lat, center_lon,
            address['latitude'], address['longitude']
        )
        
        if distance <= max_distance_km:
            nearby.append(address)
    
    logger.info(f"Found {len(nearby)} addresses within {max_distance_km}km")
    return nearby
