"""
MCP Tools - Property Intelligence Layer
4 core tools for property data access and analysis
"""

import pandas as pd
from typing import List, Dict, Optional, Any
import logging
from pathlib import Path

from mcp_server.data_loader import PropertyDataLoader

logger = logging.getLogger(__name__)


class PropertyTools:
    """
    MCP Tool Implementation
    All property data access happens through these tools
    """
    
    def __init__(self, data_loader: PropertyDataLoader):
        self.data_loader = data_loader
        
    # ========================================
    # TOOL 1: Get All Properties
    # ========================================
    
    def get_all_properties(self) -> Dict[str, Any]:
        """
        Returns all properties as structured JSON
        
        Returns:
            {
                "count": int,
                "properties": List[Dict]
            }
        """
        try:
            properties = self.data_loader.get_all_properties()
            
            return {
                "status": "success",
                "count": len(properties),
                "properties": properties
            }
            
        except Exception as e:
            logger.error(f"Error in get_all_properties: {e}")
            return {
                "status": "error",
                "message": str(e),
                "properties": []
            }
    
    # ========================================
    # TOOL 2: Filter Properties
    # ========================================
    
    def filter_properties(
        self,
        budget: Optional[int] = None,
        city: Optional[str] = None,
        property_type: Optional[str] = None,
        min_bedrooms: Optional[int] = None,
        max_budget: Optional[int] = None,
        amenities: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """
        Smart filtering based on user constraints
        
        Args:
            budget: Maximum budget in lakhs (multiply by 100000 for actual price)
            city: City name
            property_type: Type of property (Apartment/Villa/Studio)
            min_bedrooms: Minimum number of bedrooms
            max_budget: Optional upper limit
            amenities: List of required amenities
            
        Returns:
            Filtered list of properties with metadata
        """
        try:
            df = self.data_loader.load_data()
            
            # Apply filters
            if budget:
                df = df[df['price'] <= budget * 100000]
                
            if max_budget:
                df = df[df['price'] <= max_budget * 100000]
                
            if city:
                df = df[df['city'].str.lower() == city.lower()]
                
            if property_type:
                df = df[df['property_type'].str.lower() == property_type.lower()]
                
            if min_bedrooms:
                df = df[df['bedrooms'] >= min_bedrooms]
                
            if amenities:
                # Filter properties that have ALL required amenities
                for amenity in amenities:
                    df = df[df['amenities'].str.contains(amenity, case=False, na=False)]
            
            properties = df.to_dict('records')
            
            return {
                "status": "success",
                "count": len(properties),
                "filters_applied": {
                    "budget": budget,
                    "city": city,
                    "property_type": property_type,
                    "min_bedrooms": min_bedrooms,
                    "amenities": amenities
                },
                "properties": properties
            }
            
        except Exception as e:
            logger.error(f"Error in filter_properties: {e}")
            return {
                "status": "error",
                "message": str(e),
                "properties": []
            }
    
    # ========================================
    # TOOL 3: Score Properties
    # ========================================
    
    def score_properties(
        self,
        properties: List[Dict],
        user_preferences: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        AI-driven scoring of properties based on user preferences
        
        Args:
            properties: List of property dictionaries to score
            user_preferences: {
                "budget": int (in lakhs),
                "mode": "tenant" or "investor",
                "priority_amenities": List[str],
                "lifestyle_importance": float (0-1),
                "budget_importance": float (0-1),
                "location_importance": float (0-1)
            }
            
        Returns:
            Scored and ranked properties with explanations
        """
        try:
            budget = user_preferences.get('budget', 100) * 100000
            mode = user_preferences.get('mode', 'tenant')
            
            # Get importance weights
            budget_importance = user_preferences.get('budget_importance', 0.4)
            lifestyle_importance = user_preferences.get('lifestyle_importance', 0.3)
            location_importance = user_preferences.get('location_importance', 0.3)
            
            priority_amenities = user_preferences.get('priority_amenities', [])
            
            scored_properties = []
            
            for prop in properties:
                # Budget Fit Score (0-1)
                price = prop['price']
                if price <= budget:
                    budget_fit = 1.0 - (price / budget * 0.3)  # Cheaper is better
                else:
                    budget_fit = max(0, 1.0 - ((price - budget) / budget))
                
                # Lifestyle Score (based on amenities)
                prop_amenities = prop.get('amenities', '').split(',')
                prop_amenities = [a.strip() for a in prop_amenities]
                
                # Count matching amenities
                if priority_amenities:
                    matching = len(set(priority_amenities) & set(prop_amenities))
                    lifestyle_score = matching / len(priority_amenities)
                else:
                    # Default: score based on total amenity count
                    lifestyle_score = min(1.0, len(prop_amenities) / 8)
                
                # Location Score (use proximity_score)
                location_score = prop.get('proximity_score', 5) / 10.0
                
                # Value for Money (Price per sqft consideration)
                area = prop.get('area_sqft', 1000)
                price_per_sqft = price / area
                
                # Lower price per sqft is better (normalize to typical range)
                if price_per_sqft < 5000:
                    value_score = 1.0
                elif price_per_sqft < 10000:
                    value_score = 0.7
                else:
                    value_score = 0.4
                
                # Mode-specific scoring
                if mode == 'investor':
                    # Investors care more about location and value
                    final_score = (
                        budget_fit * 0.2 +
                        location_score * 0.5 +
                        value_score * 0.3
                    )
                else:  # tenant mode
                    # Tenants care more about lifestyle and budget
                    final_score = (
                        budget_fit * budget_importance +
                        lifestyle_score * lifestyle_importance +
                        location_score * location_importance
                    )
                
                # Generate explanation
                explanation = self._generate_score_explanation(
                    prop, budget_fit, lifestyle_score, location_score, 
                    value_score, mode
                )
                
                scored_properties.append({
                    **prop,
                    'budget_fit_score': round(budget_fit, 2),
                    'lifestyle_score': round(lifestyle_score, 2),
                    'location_score': round(location_score, 2),
                    'value_score': round(value_score, 2),
                    'final_score': round(final_score, 2),
                    'explanation': explanation
                })
            
            # Sort by final score
            scored_properties.sort(key=lambda x: x['final_score'], reverse=True)
            
            return {
                "status": "success",
                "count": len(scored_properties),
                "mode": mode,
                "properties": scored_properties
            }
            
        except Exception as e:
            logger.error(f"Error in score_properties: {e}")
            return {
                "status": "error",
                "message": str(e),
                "properties": []
            }
    
    def _generate_score_explanation(
        self, prop: Dict, budget_fit: float, lifestyle: float, 
        location: float, value: float, mode: str
    ) -> str:
        """Generate human-readable scoring explanation"""
        
        locality = prop.get('locality', 'Unknown')
        city = prop.get('city', 'Unknown')
        price_lakhs = prop.get('price', 0) / 100000
        
        explanation_parts = []
        
        # Budget explanation
        if budget_fit > 0.8:
            explanation_parts.append(f"Excellent budget fit at ₹{price_lakhs:.1f}L")
        elif budget_fit > 0.5:
            explanation_parts.append(f"Within budget at ₹{price_lakhs:.1f}L")
        else:
            explanation_parts.append(f"Slightly over budget at ₹{price_lakhs:.1f}L")
        
        # Location explanation
        if location > 0.8:
            explanation_parts.append(f"Prime location in {locality}, {city}")
        elif location > 0.6:
            explanation_parts.append(f"Good connectivity in {locality}")
        
        # Lifestyle/Amenities
        amenities_count = len(prop.get('amenities', '').split(','))
        if lifestyle > 0.7:
            explanation_parts.append(f"Rich amenities ({amenities_count} features)")
        
        # Mode-specific insights
        if mode == 'investor':
            if value > 0.7:
                explanation_parts.append("Strong value proposition for investment")
        else:
            if lifestyle > 0.6:
                explanation_parts.append("Great lifestyle comfort")
        
        return " • ".join(explanation_parts)
    
    # ========================================
    # TOOL 4: Compare Properties
    # ========================================
    
    def compare_properties(self, property_ids: List[str]) -> Dict[str, Any]:
        """
        Side-by-side comparison of properties
        
        Args:
            property_ids: List of property IDs to compare
            
        Returns:
            Structured comparison data
        """
        try:
            df = self.data_loader.load_data()
            
            # Filter properties by IDs
            comparison_df = df[df['property_id'].isin(property_ids)]
            
            if comparison_df.empty:
                return {
                    "status": "error",
                    "message": "No properties found with given IDs",
                    "comparison": []
                }
            
            properties = comparison_df.to_dict('records')
            
            # Calculate comparison metrics
            comparison_data = {
                "status": "success",
                "count": len(properties),
                "properties": properties,
                "stats": {
                    "avg_price": comparison_df['price'].mean(),
                    "avg_area": comparison_df['area_sqft'].mean(),
                    "price_range": {
                        "min": comparison_df['price'].min(),
                        "max": comparison_df['price'].max()
                    }
                }
            }
            
            return comparison_data
            
        except Exception as e:
            logger.error(f"Error in compare_properties: {e}")
            return {
                "status": "error",
                "message": str(e),
                "comparison": []
            }
