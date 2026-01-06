"""
Test LLM Reasoning functionality
Run this to verify LLM integration is working
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from llm import get_llm
from mcp_server import get_server


def test_llm():
    """Test LLM reasoning capabilities"""
    
    print("\n" + "="*60)
    print("🧠 TESTING LLM REASONING")
    print("="*60 + "\n")
    
    llm = get_llm()
    server = get_server()
    
    # Test 1: Basic generation
    print("TEST 1: Basic LLM Response")
    print("-" * 40)
    response = llm.generate_response(
        "In one sentence, explain why location is important for real estate."
    )
    print(f"✅ Response: {response}")
    print()
    
    # Test 2: Property recommendation
    print("TEST 2: Property Recommendation")
    print("-" * 40)
    
    # Get some properties
    filter_result = server.call_tool(
        "filter_properties",
        budget=80,
        city="Mumbai",
        min_bedrooms=2
    )
    
    properties = filter_result["properties"][:3]
    
    # Score them
    user_prefs = {
        "budget": 80,
        "mode": "tenant",
        "priority_amenities": ["Gym", "Parking"],
        "budget_importance": 0.4,
        "lifestyle_importance": 0.3,
        "location_importance": 0.3
    }
    
    score_result = server.call_tool(
        "score_properties",
        properties=properties,
        user_preferences=user_prefs
    )
    
    scored_properties = score_result["properties"]
    
    # Get recommendation
    recommendation = llm.recommend_property(
        scored_properties,
        user_prefs,
        "tenant"
    )
    
    print(f"✅ Recommendation Generated:")
    print(recommendation)
    print()
    
    # Test 3: Comparison analysis
    print("TEST 3: Comparison Analysis")
    print("-" * 40)
    
    comparison = llm.compare_properties_analysis(
        scored_properties[:2],
        "tenant"
    )
    
    print(f"✅ Comparison Generated:")
    print(comparison)
    print()
    
    # Test 4: Decision summary
    print("TEST 4: Decision Summary")
    print("-" * 40)
    
    summary = llm.generate_decision_summary(
        scored_properties[0],
        scored_properties[1:3],
        user_prefs,
        "tenant"
    )
    
    print(f"✅ Summary Generated:")
    print(summary)
    print()
    
    print("="*60)
    print("✅ ALL LLM TESTS PASSED!")
    print("="*60 + "\n")
    print("Note: Make sure Ollama is running and llama3.1 is pulled")
    print()


if __name__ == "__main__":
    test_llm()
