"""
Data loader and management for property dataset
Handles CSV loading, caching, and basic data operations
"""

import pandas as pd
from pathlib import Path
from typing import List, Dict, Optional
import logging

logger = logging.getLogger(__name__)


class PropertyDataLoader:
    """
    Manages property data loading and caching
    Single source of truth for all property data
    """
    
    def __init__(self, csv_path: Path):
        self.csv_path = csv_path
        self._data: Optional[pd.DataFrame] = None
        
    def load_data(self) -> pd.DataFrame:
        """Load property data from CSV with caching"""
        if self._data is None:
            try:
                self._data = pd.read_csv(self.csv_path)
                logger.info(f"Loaded {len(self._data)} properties from {self.csv_path}")
                
                # Data validation
                self._validate_data()
                
            except FileNotFoundError:
                logger.error(f"Properties file not found: {self.csv_path}")
                raise
            except Exception as e:
                logger.error(f"Error loading properties: {e}")
                raise
                
        return self._data
    
    def _validate_data(self):
        """Validate required columns exist"""
        required_columns = [
            'property_id', 'city', 'locality', 'price', 'area_sqft',
            'bedrooms', 'bathrooms', 'amenities', 'property_type',
            'furnishing', 'proximity_score'
        ]
        
        missing = set(required_columns) - set(self._data.columns)
        if missing:
            raise ValueError(f"Missing required columns: {missing}")
    
    def get_all_properties(self) -> List[Dict]:
        """Get all properties as list of dictionaries"""
        df = self.load_data()
        return df.to_dict('records')
    
    def get_property_by_id(self, property_id: str) -> Optional[Dict]:
        """Get a single property by ID"""
        df = self.load_data()
        result = df[df['property_id'] == property_id]
        
        if result.empty:
            return None
            
        return result.iloc[0].to_dict()
    
    def get_cities(self) -> List[str]:
        """Get unique list of cities"""
        df = self.load_data()
        return sorted(df['city'].unique().tolist())
    
    def get_property_types(self) -> List[str]:
        """Get unique list of property types"""
        df = self.load_data()
        return sorted(df['property_type'].unique().tolist())
    
    def reload(self):
        """Force reload data from CSV"""
        self._data = None
        return self.load_data()
