"""
Scoring Utilities
Helper functions for property scoring and ranking
"""

import pandas as pd
from typing import List, Dict, Any


def normalize_score(value: float, min_val: float, max_val: float) -> float:
    """Normalize a value to 0-1 range"""
    if max_val == min_val:
        return 0.5
    return (value - min_val) / (max_val - min_val)


def calculate_price_per_sqft(price: float, area: float) -> float:
    """Calculate price per square foot"""
    if area == 0:
        return 0
    return price / area


def count_amenities(amenities_string: str) -> int:
    """Count number of amenities from comma-separated string"""
    if not amenities_string:
        return 0
    return len([a.strip() for a in amenities_string.split(',') if a.strip()])


def get_budget_category(price: float) -> str:
    """Categorize property by price"""
    price_lakhs = price / 100000
    
    if price_lakhs < 50:
        return "Budget-Friendly"
    elif price_lakhs < 100:
        return "Mid-Range"
    elif price_lakhs < 150:
        return "Premium"
    else:
        return "Luxury"


def format_price(price: float) -> str:
    """Format price in Indian Lakhs/Crores"""
    lakhs = price / 100000
    
    if lakhs >= 100:
        crores = lakhs / 100
        return f"₹{crores:.2f} Cr"
    else:
        return f"₹{lakhs:.1f} L"


def get_property_highlights(property_data: Dict) -> List[str]:
    """Extract key highlights from property data"""
    highlights = []
    
    # Bedrooms
    highlights.append(f"{property_data['bedrooms']}BHK")
    
    # Area
    highlights.append(f"{property_data['area_sqft']} sqft")
    
    # Type
    highlights.append(property_data['property_type'])
    
    # Furnishing
    if property_data['furnishing'] == 'Fully-Furnished':
        highlights.append("Fully Furnished")
    elif property_data['furnishing'] == 'Semi-Furnished':
        highlights.append("Semi Furnished")
    
    # Premium amenities
    amenities = property_data.get('amenities', '').lower()
    if 'swimming pool' in amenities:
        highlights.append("Pool")
    if 'gym' in amenities:
        highlights.append("Gym")
    if 'parking' in amenities:
        highlights.append("Parking")
    
    return highlights


def calculate_value_score(
    price: float,
    area: float,
    amenities_count: int,
    location_score: float
) -> float:
    """
    Calculate overall value-for-money score
    Considers price, space, amenities, and location
    """
    
    # Price per sqft efficiency (lower is better)
    price_per_sqft = calculate_price_per_sqft(price, area)
    
    # Normalize to typical range (3000-15000 per sqft)
    if price_per_sqft < 4000:
        price_efficiency = 1.0
    elif price_per_sqft < 8000:
        price_efficiency = 0.7
    else:
        price_efficiency = 0.4
    
    # Amenities score
    amenity_score = min(1.0, amenities_count / 8)
    
    # Combine factors
    value_score = (
        price_efficiency * 0.4 +
        amenity_score * 0.3 +
        location_score * 0.3
    )
    
    return round(value_score, 2)


def rank_properties_by_criteria(
    properties: List[Dict],
    criteria: str = 'final_score'
) -> List[Dict]:
    """
    Rank properties by specified criteria
    
    Args:
        properties: List of property dictionaries
        criteria: Score field to rank by
        
    Returns:
        Sorted list of properties
    """
    
    return sorted(
        properties,
        key=lambda x: x.get(criteria, 0),
        reverse=True
    )


def get_score_color(score: float) -> str:
    """Get color code for score visualization"""
    if score >= 0.8:
        return "#09AB3B"  # Green
    elif score >= 0.6:
        return "#00D4FF"  # Blue
    elif score >= 0.4:
        return "#FFA500"  # Orange
    else:
        return "#FF4B4B"  # Red


def get_score_badge(score: float) -> str:
    """Get text badge for score"""
    if score >= 0.8:
        return "⭐ Excellent Match"
    elif score >= 0.6:
        return "✅ Good Match"
    elif score >= 0.4:
        return "👍 Fair Match"
    else:
        return "⚠️ Consider Alternatives"
