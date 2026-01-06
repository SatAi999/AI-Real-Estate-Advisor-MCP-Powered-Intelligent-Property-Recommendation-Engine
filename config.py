"""
Configuration settings for AI Real Estate Advisor
Centralized config for MCP server, LLM, and UI
"""

import os
from pathlib import Path

# Project Paths
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
PROPERTIES_FILE = DATA_DIR / "properties.csv"

# MCP Server Configuration
MCP_SERVER_HOST = "localhost"
MCP_SERVER_PORT = 5000

# LLM Configuration (Ollama)
OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_MODEL = "llama2"  # Using available llama2 model
LLM_TEMPERATURE = 0.3  # Lower for more consistent reasoning
LLM_MAX_TOKENS = 1024

# Streamlit UI Configuration
APP_TITLE = "🏠 AI Real Estate Advisor"
APP_ICON = "🏠"
PAGE_CONFIG = {
    "page_title": APP_TITLE,
    "page_icon": APP_ICON,
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# Scoring Configuration (Dynamic - LLM decides final weights)
SCORING_FACTORS = {
    "budget_fit": "How well property matches budget constraints",
    "lifestyle": "Amenities and comfort level",
    "location": "Proximity to key areas and future value",
    "value_for_money": "Price per sqft and overall deal quality"
}

# UI Color Scheme
COLORS = {
    "primary": "#FF4B4B",
    "secondary": "#0068C9",
    "success": "#09AB3B",
    "warning": "#FFA500",
    "info": "#00D4FF"
}

# Property Filters
CITIES = ["Mumbai", "Bangalore", "Delhi", "Pune", "Hyderabad"]
PROPERTY_TYPES = ["Apartment", "Villa", "Studio"]
FURNISHING_OPTIONS = ["Fully-Furnished", "Semi-Furnished", "Unfurnished"]

# Budget Ranges (in Lakhs)
MIN_BUDGET = 15  # 15 Lakhs
MAX_BUDGET = 250  # 2.5 Crores
DEFAULT_BUDGET = 80  # 80 Lakhs

# Preferences
USER_MODES = {
    "tenant": "Tenant Mode - Focus on Lifestyle & Amenities",
    "investor": "Investor Mode - Focus on ROI & Location Value"
}
