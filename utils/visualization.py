"""
Visualization Components
Reusable UI components for Streamlit
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from typing import Dict, List
from utils.scoring import (
    format_price,
    get_score_color,
    get_score_badge,
    get_property_highlights,
    calculate_price_per_sqft
)


def render_property_card(property_data: Dict, show_scores: bool = True):
    """
    Render a professional property card
    
    Args:
        property_data: Property dictionary with scores
        show_scores: Whether to show scoring details
    """
    
    # Header with score badge
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.markdown(f"### 🏠 {property_data['locality']}, {property_data['city']}")
        st.markdown(f"**{property_data['property_id']}** • {property_data['property_type']}")
    
    with col2:
        if show_scores and 'final_score' in property_data:
            score = property_data['final_score']
            badge = get_score_badge(score)
            color = get_score_color(score)
            
            st.markdown(
                f"<div style='text-align: center; padding: 10px; background-color: {color}20; border-radius: 8px;'>"
                f"<h2 style='margin: 0; color: {color};'>{score:.2f}</h2>"
                f"<small>{badge}</small>"
                f"</div>",
                unsafe_allow_html=True
            )
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("💰 Price", format_price(property_data['price']))
    
    with col2:
        st.metric("📐 Area", f"{property_data['area_sqft']} sqft")
    
    with col3:
        st.metric("🛏️ Bedrooms", property_data['bedrooms'])
    
    with col4:
        price_per_sqft = calculate_price_per_sqft(
            property_data['price'],
            property_data['area_sqft']
        )
        st.metric("📊 Price/sqft", f"₹{price_per_sqft:,.0f}")
    
    # Highlights
    highlights = get_property_highlights(property_data)
    st.markdown("**Highlights:** " + " • ".join(highlights))
    
    # Amenities
    with st.expander("🎯 Amenities & Features"):
        amenities = property_data['amenities'].split(',')
        amenity_cols = st.columns(3)
        
        for i, amenity in enumerate(amenities):
            with amenity_cols[i % 3]:
                st.markdown(f"✓ {amenity.strip()}")
    
    # Scores breakdown
    if show_scores and 'budget_fit_score' in property_data:
        with st.expander("📊 Score Breakdown"):
            scores = {
                "Budget Fit": property_data.get('budget_fit_score', 0),
                "Lifestyle": property_data.get('lifestyle_score', 0),
                "Location": property_data.get('location_score', 0),
                "Value": property_data.get('value_score', 0)
            }
            
            for label, value in scores.items():
                st.progress(value, text=f"{label}: {value:.2f}")
    
    st.divider()


def render_comparison_table(properties: List[Dict]):
    """
    Render side-by-side comparison table
    
    Args:
        properties: List of properties to compare
    """
    
    if not properties:
        st.warning("No properties to compare")
        return
    
    # Create comparison dataframe
    comparison_data = []
    
    for prop in properties:
        comparison_data.append({
            "Property ID": prop['property_id'],
            "Location": f"{prop['locality']}, {prop['city']}",
            "Price": format_price(prop['price']),
            "Size": f"{prop['bedrooms']}BHK",
            "Area": f"{prop['area_sqft']} sqft",
            "Type": prop['property_type'],
            "Furnishing": prop['furnishing'],
            "Overall Score": f"{prop.get('final_score', 0):.2f}",
            "Budget Fit": f"{prop.get('budget_fit_score', 0):.2f}",
            "Lifestyle": f"{prop.get('lifestyle_score', 0):.2f}",
            "Location": f"{prop.get('location_score', 0):.2f}"
        })
    
    df = pd.DataFrame(comparison_data)
    
    # Style the dataframe
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )


def render_score_chart(properties: List[Dict], top_n: int = 5):
    """
    Render score comparison chart
    
    Args:
        properties: List of scored properties
        top_n: Number of top properties to show
    """
    
    top_properties = properties[:top_n]
    
    if not top_properties:
        return
    
    # Prepare data
    labels = [f"{p['property_id']}\n{p['locality']}" for p in top_properties]
    scores = [p.get('final_score', 0) for p in top_properties]
    colors = [get_score_color(s) for s in scores]
    
    # Create bar chart
    fig = go.Figure(data=[
        go.Bar(
            x=labels,
            y=scores,
            marker_color=colors,
            text=[f"{s:.2f}" for s in scores],
            textposition='outside'
        )
    ])
    
    fig.update_layout(
        title="Top Properties Score Comparison",
        xaxis_title="Property",
        yaxis_title="Overall Score",
        yaxis_range=[0, 1.1],
        height=400,
        showlegend=False
    )
    
    st.plotly_chart(fig, use_container_width=True)


def render_ai_reasoning_box(reasoning_text: str):
    """
    Render AI reasoning in a styled box
    
    Args:
        reasoning_text: AI-generated explanation
    """
    
    st.markdown(
        f"""
        <div style='
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            border-radius: 10px;
            color: white;
            margin: 20px 0;
        '>
            <h3 style='margin-top: 0; color: white;'>🧠 AI Analysis</h3>
            <div style='background: rgba(255,255,255,0.1); padding: 15px; border-radius: 8px;'>
                {reasoning_text}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def render_stat_card(label: str, value: str, icon: str = "📊"):
    """Render a metric card"""
    st.markdown(
        f"""
        <div style='
            background: #f8f9fa;
            padding: 15px;
            border-radius: 8px;
            text-align: center;
            border-left: 4px solid #667eea;
        '>
            <h3 style='margin: 0; color: #667eea;'>{icon}</h3>
            <h2 style='margin: 10px 0; color: #333;'>{value}</h2>
            <p style='margin: 0; color: #666;'>{label}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def render_progress_spinner(message: str = "AI is analyzing properties..."):
    """Render loading spinner with message"""
    with st.spinner(message):
        return st.empty()
