"""
AI Real Estate Advisor - Main Application
Production-grade PropTech Decision Intelligence System

Architecture:
    Streamlit UI → LLM Reasoning → MCP Server → Property Data
"""

import streamlit as st
import pandas as pd
from typing import List, Dict, Any
import logging

# Import our modules
import config
from mcp_server import get_server
from llm import get_llm
from utils import (
    render_property_card,
    render_comparison_table,
    render_score_chart,
    render_ai_reasoning_box,
    render_stat_card,
    format_price
)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Page Configuration
st.set_page_config(**config.PAGE_CONFIG)

# Custom CSS
st.markdown("""
<style>
    .main {
        padding: 2rem;
    }
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        height: 3em;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: bold;
        border: none;
    }
    .stButton>button:hover {
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
    h1, h2, h3 {
        color: #333;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 24px;
    }
    .stTabs [data-baseweb="tab"] {
        padding: 10px 24px;
        background-color: #f0f2f6;
        border-radius: 8px;
    }
</style>
""", unsafe_allow_html=True)


# ========================================
# INITIALIZE SYSTEM
# ========================================

@st.cache_resource
def initialize_system():
    """Initialize MCP Server and LLM (cached)"""
    try:
        server = get_server()
        llm = get_llm()
        logger.info("System initialized successfully")
        return server, llm
    except Exception as e:
        logger.error(f"System initialization failed: {e}")
        st.error(f"⚠️ Initialization Error: {e}")
        st.stop()


server, llm = initialize_system()


# ========================================
# SIDEBAR - USER INPUT
# ========================================

with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/1170/1170612.png", width=80)
    st.title("🏠 Property Advisor")
    st.markdown("---")
    
    # User Mode Selection
    st.subheader("📊 Advisory Mode")
    mode_choice = st.radio(
        "Select your profile:",
        options=list(config.USER_MODES.keys()),
        format_func=lambda x: config.USER_MODES[x],
        key="mode"
    )
    
    st.markdown("---")
    
    # Budget
    st.subheader("💰 Budget")
    budget = st.slider(
        "Maximum Budget (in Lakhs)",
        min_value=config.MIN_BUDGET,
        max_value=config.MAX_BUDGET,
        value=config.DEFAULT_BUDGET,
        step=5,
        key="budget"
    )
    
    st.markdown(f"**Budget Range:** ₹{budget}L (~₹{budget/100:.2f} Cr)")
    
    st.markdown("---")
    
    # Location Filters
    st.subheader("📍 Location")
    city = st.selectbox(
        "Select City",
        options=["All Cities"] + config.CITIES,
        key="city"
    )
    
    st.markdown("---")
    
    # Property Type
    st.subheader("🏢 Property Type")
    property_type = st.selectbox(
        "Type",
        options=["All Types"] + config.PROPERTY_TYPES,
        key="property_type"
    )
    
    # Bedrooms
    bedrooms = st.selectbox(
        "Minimum Bedrooms",
        options=[1, 2, 3, 4, 5],
        index=1,
        key="bedrooms"
    )
    
    st.markdown("---")
    
    # Amenities (Multi-select)
    st.subheader("🎯 Priority Amenities")
    priority_amenities = st.multiselect(
        "Must-have features",
        options=["Gym", "Swimming Pool", "Parking", "Security", "Garden", 
                 "Club House", "Children Play Area", "Power Backup"],
        default=["Parking", "Security"],
        key="amenities"
    )
    
    st.markdown("---")
    
    # Advanced Preferences
    with st.expander("⚙️ Advanced Preferences"):
        budget_importance = st.slider("Budget Importance", 0.0, 1.0, 0.4, 0.1)
        lifestyle_importance = st.slider("Lifestyle Importance", 0.0, 1.0, 0.3, 0.1)
        location_importance = st.slider("Location Importance", 0.0, 1.0, 0.3, 0.1)
    
    st.markdown("---")
    
    # Search Button
    search_clicked = st.button("🔍 Find Best Properties", type="primary")


# ========================================
# MAIN CONTENT
# ========================================

# Header
st.title("🏠 AI Real Estate Advisor")
st.markdown("""
**Your Personal Property Intelligence System**  
Transparent recommendations powered by AI reasoning, not just filters.
""")

st.markdown("---")

# Only proceed if search is clicked
if search_clicked:
    
    # ========================================
    # STEP 1: FILTER PROPERTIES (MCP)
    # ========================================
    
    with st.spinner("🔍 Searching properties..."):
        
        filter_params = {
            "budget": budget,
            "min_bedrooms": bedrooms
        }
        
        if city != "All Cities":
            filter_params["city"] = city
        
        if property_type != "All Types":
            filter_params["property_type"] = property_type
        
        if priority_amenities:
            filter_params["amenities"] = priority_amenities
        
        # Call MCP Tool 2: filter_properties
        filter_result = server.call_tool("filter_properties", **filter_params)
        
        if filter_result["status"] != "success":
            st.error(f"❌ Error: {filter_result.get('message', 'Unknown error')}")
            st.stop()
        
        filtered_properties = filter_result["properties"]
        
        if not filtered_properties:
            st.warning("😞 No properties found matching your criteria. Try adjusting filters.")
            st.stop()
    
    st.success(f"✅ Found {len(filtered_properties)} properties matching your criteria")
    
    # ========================================
    # STEP 2: SCORE PROPERTIES (MCP + AI)
    # ========================================
    
    with st.spinner("🧠 AI is analyzing and scoring properties..."):
        
        user_preferences = {
            "budget": budget,
            "mode": mode_choice,
            "priority_amenities": priority_amenities,
            "budget_importance": budget_importance,
            "lifestyle_importance": lifestyle_importance,
            "location_importance": location_importance
        }
        
        # Call MCP Tool 3: score_properties
        score_result = server.call_tool(
            "score_properties",
            properties=filtered_properties,
            user_preferences=user_preferences
        )
        
        if score_result["status"] != "success":
            st.error(f"❌ Scoring Error: {score_result.get('message')}")
            st.stop()
        
        scored_properties = score_result["properties"]
    
    # ========================================
    # STEP 3: LLM REASONING
    # ========================================
    
    with st.spinner("🤔 Generating AI recommendations..."):
        
        # Get top 5 for LLM analysis
        top_properties = scored_properties[:5]
        
        # Generate recommendation
        ai_recommendation = llm.recommend_property(
            top_properties,
            user_preferences,
            mode_choice
        )
        
        # Generate comparison analysis
        if len(scored_properties) >= 3:
            comparison_analysis = llm.compare_properties_analysis(
                scored_properties[:3],
                mode_choice
            )
        else:
            comparison_analysis = ""
    
    # ========================================
    # UI SECTION 1: BEST MATCH
    # ========================================
    
    st.markdown("## 🎯 Your Best Match")
    st.markdown("AI-selected property that best fits your needs")
    
    best_property = scored_properties[0]
    
    # Render best match card
    col1, col2 = st.columns([2, 1])
    
    with col1:
        render_property_card(best_property, show_scores=True)
    
    with col2:
        st.markdown("### 📊 Quick Stats")
        render_stat_card(
            "Overall Match Score",
            f"{best_property['final_score']:.1%}",
            "⭐"
        )
        st.markdown("<br>", unsafe_allow_html=True)
        render_stat_card(
            "Price Category",
            format_price(best_property['price']),
            "💰"
        )
        st.markdown("<br>", unsafe_allow_html=True)
        render_stat_card(
            "Location Score",
            f"{best_property.get('location_score', 0):.1f}/1.0",
            "📍"
        )
    
    st.markdown("---")
    
    # ========================================
    # UI SECTION 2: AI REASONING
    # ========================================
    
    st.markdown("## 🧠 AI Reasoning & Recommendation")
    
    # Render AI recommendation in styled box
    render_ai_reasoning_box(ai_recommendation)
    
    # Expandable detailed explanation
    with st.expander("📖 Understanding the Scores"):
        st.markdown(f"""
        **How scoring works in {config.USER_MODES[mode_choice]}:**
        
        - **Budget Fit ({best_property.get('budget_fit_score', 0):.2f})**: How well the property matches your ₹{budget}L budget
        - **Lifestyle ({best_property.get('lifestyle_score', 0):.2f})**: Amenities and comfort level
        - **Location ({best_property.get('location_score', 0):.2f})**: Proximity score and area value
        - **Overall ({best_property.get('final_score', 0):.2f})**: Weighted combination based on your mode
        
        {"*Investor mode prioritizes location and value.*" if mode_choice == 'investor' else "*Tenant mode prioritizes lifestyle and budget fit.*"}
        """)
    
    st.markdown("---")
    
    # ========================================
    # UI SECTION 3: COMPARISON
    # ========================================
    
    st.markdown("## 📊 Top 3 Properties Comparison")
    
    if len(scored_properties) >= 3:
        
        # Tabs for different views
        tab1, tab2, tab3 = st.tabs(["📋 Comparison Table", "📈 Score Chart", "🔍 Detailed Cards"])
        
        with tab1:
            st.markdown("**Side-by-side comparison of your top matches**")
            render_comparison_table(scored_properties[:3])
            
            # Download option
            comparison_df = pd.DataFrame(scored_properties[:3])
            csv = comparison_df.to_csv(index=False)
            st.download_button(
                label="📥 Download Comparison (CSV)",
                data=csv,
                file_name="property_comparison.csv",
                mime="text/csv"
            )
        
        with tab2:
            st.markdown("**Visual score comparison**")
            render_score_chart(scored_properties[:5])
            
            if comparison_analysis:
                st.markdown("### 💡 Comparative Insights")
                st.info(comparison_analysis)
        
        with tab3:
            st.markdown("**Detailed property information**")
            for i, prop in enumerate(scored_properties[:3], 1):
                st.markdown(f"### Property {i}")
                render_property_card(prop, show_scores=True)
    
    else:
        st.info("Not enough properties for detailed comparison. Showing available properties:")
        for prop in scored_properties:
            render_property_card(prop, show_scores=True)
    
    st.markdown("---")
    
    # ========================================
    # UI SECTION 4: DECISION SUMMARY
    # ========================================
    
    st.markdown("## ✅ Final Recommendation")
    
    with st.spinner("Generating final decision summary..."):
        
        decision_summary = llm.generate_decision_summary(
            best_property,
            scored_properties[1:4] if len(scored_properties) > 1 else [],
            user_preferences,
            mode_choice
        )
    
    st.success("**AI Decision Summary**")
    st.markdown(decision_summary)
    
    # Action buttons
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("📅 Schedule Site Visit"):
            st.balloons()
            st.success(f"✅ Site visit request logged for {best_property['property_id']}")
    
    with col2:
        if st.button("📧 Contact Agent"):
            st.info("Agent contact feature would open here")
    
    with col3:
        if st.button("❤️ Save to Favorites"):
            st.success("Property saved to your favorites!")
    
    st.markdown("---")
    
    # ========================================
    # ADDITIONAL INSIGHTS
    # ========================================
    
    with st.expander("🔍 View All Matching Properties"):
        st.markdown(f"**All {len(scored_properties)} properties ranked by match score:**")
        
        for i, prop in enumerate(scored_properties, 1):
            with st.container():
                col1, col2, col3, col4 = st.columns([1, 3, 2, 1])
                
                with col1:
                    st.markdown(f"**#{i}**")
                
                with col2:
                    st.markdown(f"**{prop['property_id']}** - {prop['locality']}, {prop['city']}")
                
                with col3:
                    st.markdown(f"₹{prop['price']/100000:.1f}L • {prop['bedrooms']}BHK • {prop['area_sqft']} sqft")
                
                with col4:
                    score = prop.get('final_score', 0)
                    color = "#09AB3B" if score >= 0.7 else "#FFA500" if score >= 0.5 else "#FF4B4B"
                    st.markdown(f"<span style='color: {color}; font-weight: bold;'>{score:.2f}</span>", 
                              unsafe_allow_html=True)
                
                st.markdown("---")

else:
    # Welcome Screen
    st.markdown("## 👋 Welcome to AI Real Estate Advisor")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### 🎯 What We Do
        
        Unlike traditional property portals that just show filters, we use **AI Decision Intelligence** to:
        
        ✅ Analyze your priorities (budget vs lifestyle vs location)  
        ✅ Score properties with transparent reasoning  
        ✅ Explain trade-offs honestly  
        ✅ Recommend the best match for YOU  
        
        ### 🧠 Powered By
        
        - **MCP Server** - Structured property data access
        - **Local LLaMA** - AI reasoning (privacy-first)
        - **Smart Scoring** - Multi-criteria decision analysis
        """)
    
    with col2:
        st.markdown("""
        ### 🚀 How It Works
        
        1. **Set Your Preferences** → Use the sidebar to define budget, location, amenities
        
        2. **AI Analysis** → Our system filters, scores, and ranks properties
        
        3. **Transparent Reasoning** → See WHY each property is recommended
        
        4. **Make Decision** → Get actionable recommendations
        
        ### 📊 Sample Dataset
        
        - **60+ Properties** across 5 major cities
        - **Price Range**: ₹15L - ₹2.5Cr
        - **Apartment, Villa, Studio types**
        """)
    
    st.info("👈 **Get Started:** Configure your preferences in the sidebar and click 'Find Best Properties'")
    
    # Show sample stats
    st.markdown("---")
    st.markdown("### 📈 Quick Stats")
    
    all_props_result = server.call_tool("get_all_properties")
    if all_props_result["status"] == "success":
        total_count = all_props_result["count"]
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            render_stat_card("Total Properties", str(total_count), "🏠")
        
        with col2:
            render_stat_card("Cities Covered", str(len(config.CITIES)), "📍")
        
        with col3:
            render_stat_card("AI-Powered", "100%", "🧠")
        
        with col4:
            render_stat_card("Local LLM", "Privacy-First", "🔒")


# ========================================
# FOOTER
# ========================================

st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 20px;'>
    <p><strong>AI Real Estate Advisor</strong> • Production PropTech System</p>
    <p style='font-size: 0.9em;'>MCP + Local LLaMA + Streamlit • Built with ❤️ for intelligent property decisions</p>
    <p style='font-size: 0.8em;'>🔒 Your data stays local • 🧠 AI reasoning you can trust • 📊 Transparent scoring</p>
</div>
""", unsafe_allow_html=True)
