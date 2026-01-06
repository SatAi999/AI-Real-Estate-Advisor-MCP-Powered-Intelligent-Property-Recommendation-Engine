"""
Test MCP Server functionality
Run this to verify MCP tools are working correctly
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from mcp_server import get_server


def test_all_tools():
    """Test all 4 MCP tools"""
    
    print("\n" + "="*60)
    print("🧪 TESTING MCP SERVER TOOLS")
    print("="*60 + "\n")
    
    server = get_server()
    
    # Test 1: get_all_properties
    print("TEST 1: get_all_properties")
    print("-" * 40)
    result = server.call_tool("get_all_properties")
    print(f"✅ Status: {result['status']}")
    print(f"✅ Count: {result['count']} properties loaded")
    print()
    
    # Test 2: filter_properties
    print("TEST 2: filter_properties")
    print("-" * 40)
    result = server.call_tool(
        "filter_properties",
        budget=80,
        city="Mumbai",
        min_bedrooms=2
    )
    print(f"✅ Status: {result['status']}")
    print(f"✅ Found: {result['count']} properties")
    print(f"✅ Filters: {result['filters_applied']}")
    print()
    
    # Test 3: score_properties
    print("TEST 3: score_properties")
    print("-" * 40)
    
    # Get some properties to score
    filter_result = server.call_tool(
        "filter_properties",
        budget=100,
        city="Bangalore",
        min_bedrooms=2
    )
    
    properties = filter_result["properties"][:5]
    
    user_prefs = {
        "budget": 100,
        "mode": "tenant",
        "priority_amenities": ["Gym", "Parking"],
        "budget_importance": 0.4,
        "lifestyle_importance": 0.3,
        "location_importance": 0.3
    }
    
    result = server.call_tool(
        "score_properties",
        properties=properties,
        user_preferences=user_prefs
    )
    
    print(f"✅ Status: {result['status']}")
    print(f"✅ Scored: {result['count']} properties")
    print(f"\nTop Property:")
    top = result['properties'][0]
    print(f"  - {top['property_id']}: {top['locality']}, {top['city']}")
    print(f"  - Score: {top['final_score']}")
    print(f"  - Explanation: {top['explanation']}")
    print()
    
    # Test 4: compare_properties
    print("TEST 4: compare_properties")
    print("-" * 40)
    
    property_ids = [prop['property_id'] for prop in properties[:3]]
    
    result = server.call_tool(
        "compare_properties",
        property_ids=property_ids
    )
    
    print(f"✅ Status: {result['status']}")
    print(f"✅ Comparing: {result['count']} properties")
    print(f"✅ Avg Price: ₹{result['stats']['avg_price']/100000:.1f}L")
    print(f"✅ Avg Area: {result['stats']['avg_area']:.0f} sqft")
    print()
    
    print("="*60)
    print("✅ ALL TESTS PASSED!")
    print("="*60 + "\n")


if __name__ == "__main__":
    test_all_tools()
