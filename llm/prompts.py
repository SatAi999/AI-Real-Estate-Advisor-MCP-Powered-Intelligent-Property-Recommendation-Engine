"""
LLM Prompts - Structured Reasoning Templates
Clean, professional prompts for real estate advisory
"""

from typing import Dict, List, Any


def get_property_recommendation_prompt(
    properties: List[Dict],
    user_preferences: Dict[str, Any],
    mode: str
) -> str:
    """
    Generate prompt for property recommendation reasoning
    
    Args:
        properties: Top scored properties
        user_preferences: User's stated preferences
        mode: 'tenant' or 'investor'
    """
    
    mode_context = {
        'tenant': "You are advising someone looking for a property to live in. Focus on lifestyle, comfort, and daily convenience.",
        'investor': "You are advising an investor. Focus on price efficiency, location value, and ROI potential."
    }
    
    # Format top properties for context
    property_summaries = []
    for i, prop in enumerate(properties[:3], 1):
        summary = f"""
Property {i} ({prop['property_id']}):
- Location: {prop['locality']}, {prop['city']}
- Price: ₹{prop['price']/100000:.1f} Lakhs
- Size: {prop['bedrooms']}BHK, {prop['area_sqft']} sqft
- Type: {prop['property_type']}, {prop['furnishing']}
- Amenities: {prop['amenities']}
- Scores: Budget={prop.get('budget_fit_score', 0)}, Lifestyle={prop.get('lifestyle_score', 0)}, Location={prop.get('location_score', 0)}
"""
        property_summaries.append(summary)
    
    budget = user_preferences.get('budget', 100)
    
    prompt = f"""You are a professional real estate advisor providing transparent, analytical recommendations.

{mode_context[mode]}

USER CONTEXT:
- Budget: ₹{budget} Lakhs
- Mode: {mode.upper()}
- Priorities: {"Lifestyle and amenities" if mode == 'tenant' else "Investment value and location"}

TOP PROPERTIES TO EVALUATE:
{''.join(property_summaries)}

YOUR TASK:
1. Analyze which property is the BEST match overall
2. Explain WHY it wins (be specific with data points)
3. Highlight ONE key trade-off or consideration
4. Be honest - no property is perfect

RESPONSE FORMAT:
**Best Match:** [Property ID and name]

**Why This Property:**
[2-3 clear sentences explaining the recommendation using specific metrics]

**Key Consideration:**
[1 honest trade-off or thing to be aware of]

**Alternative:**
[Briefly mention the second-best option and why]

Keep your response analytical, transparent, and under 150 words.
"""
    
    return prompt


def get_comparison_analysis_prompt(
    properties: List[Dict],
    mode: str
) -> str:
    """
    Generate prompt for comparing multiple properties
    """
    
    property_summaries = []
    for prop in properties:
        summary = f"""
{prop['property_id']} - {prop['locality']}, {prop['city']}:
- ₹{prop['price']/100000:.1f}L, {prop['bedrooms']}BHK, {prop['area_sqft']} sqft
- {prop['property_type']}, {prop['furnishing']}
- Proximity Score: {prop.get('proximity_score', 0)}/10
"""
        property_summaries.append(summary)
    
    focus = "investment potential and value" if mode == 'investor' else "lifestyle quality and amenities"
    
    prompt = f"""Compare these properties focusing on {focus}:

{''.join(property_summaries)}

Provide a brief comparative analysis (3-4 sentences):
1. Which property offers the best overall value?
2. What is each property's unique strength?
3. What should the user prioritize when choosing?

Be direct and analytical.
"""
    
    return prompt


def get_scoring_explanation_prompt(
    property_data: Dict,
    scores: Dict[str, float],
    mode: str
) -> str:
    """
    Generate prompt to explain scoring logic
    """
    
    prompt = f"""Explain why this property received these scores as a {mode}:

Property: {property_data['locality']}, {property_data['city']}
- Price: ₹{property_data['price']/100000:.1f} Lakhs
- Size: {property_data['bedrooms']}BHK, {property_data['area_sqft']} sqft
- Amenities: {property_data['amenities']}

Scores:
- Budget Fit: {scores.get('budget_fit_score', 0)}/1.0
- Lifestyle: {scores.get('lifestyle_score', 0)}/1.0
- Location: {scores.get('location_score', 0)}/1.0

In 2-3 sentences, explain what drives these scores and what it means for the user.
"""
    
    return prompt


def get_trade_off_analysis_prompt(
    property1: Dict,
    property2: Dict
) -> str:
    """
    Generate prompt for trade-off analysis between two properties
    """
    
    prompt = f"""Analyze the trade-offs between these two properties:

Option A: {property1['locality']}, {property1['city']}
- ₹{property1['price']/100000:.1f}L, {property1['bedrooms']}BHK, {property1['area_sqft']} sqft
- Amenities: {property1['amenities']}

Option B: {property2['locality']}, {property2['city']}
- ₹{property2['price']/100000:.1f}L, {property2['bedrooms']}BHK, {property2['area_sqft']} sqft
- Amenities: {property2['amenities']}

In 3 sentences:
1. What do you gain by choosing Option A over B?
2. What do you lose?
3. Which should the user choose and why?
"""
    
    return prompt


# System Prompt (Used for all LLM calls)
SYSTEM_PROMPT = """You are a professional real estate advisor with expertise in property analysis and investment strategy.

Your communication style:
- Analytical and data-driven
- Transparent about trade-offs
- Honest (acknowledge limitations)
- Concise and actionable
- No marketing hype

You understand:
- Budget constraints matter
- Location affects long-term value
- Amenities drive lifestyle quality
- No property is perfect - there are always trade-offs

When making recommendations:
1. Use specific data points (price, sqft, scores)
2. Explain your reasoning clearly
3. Acknowledge what users might sacrifice
4. Be genuinely helpful, not salesy
"""
