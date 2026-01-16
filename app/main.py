import streamlit as st
import pandas as pd
import plotly.express as px
import sys
import os

# Add app directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.config.settings import (
    CURRENCY_MAP, PRICE_MULTIPLIER, CONSTRUCTION_COST_PER_SQFT,
    CONDITION_MULTIPLIER, COUNTRIES, AREA_UNITS_SUBCONTINENT,
    MODEL_OPTIONS, QUALITY_OPTIONS, CONDITION_OPTIONS
)
from app.utils.converters import convert_to_sqft, process_data_for_display
from app.utils.analyzers import ModelConfidence
from app.models.training import ModelTrainer

# Initialize models
@st.cache_resource
def load_models():
    return ModelTrainer()

model_trainer = load_models()

# Page config
st.set_page_config(page_title="House Price Calculator", page_icon="🏠", layout="wide")

# Custom CSS
st.markdown("""
<style>
.main-header {
    font-size: 2.5rem;
    color: #1f77b4;
    text-align: center;
    margin-bottom: 1rem;
}
.price-box {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 1.5rem;
    border-radius: 10px;
    color: white;
    text-align: center;
    margin: 1rem 0;
}
.cost-box {
    background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
    padding: 1rem;
    border-radius: 8px;
    color: white;
    text-align: center;
    margin: 0.5rem 0;
}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<h1 class="main-header">🏠  House Price & Construction Calculator</h1>', unsafe_allow_html=True)
st.markdown("### Predict house prices and construction costs with AI")

# Sidebar
st.sidebar.title("⚙️ Settings")
st.sidebar.markdown("**Developer:** Imtiaz Hussain")

# Country selection
country = st.selectbox("🌍 Select Country", COUNTRIES)

# Area unit selection based on country
if country in ["Pakistan", "India"]:
    area_unit = st.selectbox("📏 Area Unit", AREA_UNITS_SUBCONTINENT)
else:
    area_unit = "Square Feet"
    st.info(f"Area unit for {country}: Square Feet")

# Model selection
model_choice = st.sidebar.selectbox("🤖 Choose Model", MODEL_OPTIONS)

# Get model scores
model_scores = model_trainer.get_model_scores()
df = model_trainer.get_dataframe()

# Input section
st.subheader("🏠 Enter House Details")

col1, col2, col3, col4 = st.columns(4)

with col1:
    if country in ["Pakistan", "India"]:
        area_input = st.number_input(f"🏠 Area ({area_unit})", min_value=1.0, max_value=100.0, value=5.0, step=0.5)
        area = convert_to_sqft(area_input, area_unit)
    else:
        area = st.number_input("🏠 Area (sq ft)", min_value=500, max_value=8000, value=2000)
        area_input = area

with col2:
    rooms = st.number_input("🛏️ Bedrooms", min_value=1, max_value=10, value=3)

with col3:
    bathrooms = st.number_input("🚿 Bathrooms", min_value=1, max_value=8, value=2)

with col4:
    age = st.number_input("📅 House Age (years)", min_value=0, max_value=50, value=10)

# Additional features
st.subheader("🎨 Construction & Location Options")

col1, col2, col3 = st.columns(3)
with col1:
    location_premium = st.slider("📍 Location Premium (%)", min_value=-20, max_value=50, value=0)
with col2:
    condition_factor = st.selectbox("🏠 House Condition", CONDITION_OPTIONS)
with col3:
    construction_quality = st.selectbox("🏗️ Construction Quality", QUALITY_OPTIONS)

# Construction details
st.subheader("🛠️ Construction Calculator")
col1, col2 = st.columns(2)
with col1:
    covered_area_percentage = st.slider("🏠 Covered Area (%)", min_value=30, max_value=80, value=50)
with col2:
    floors = st.selectbox("🏢 Number of Floors", [1, 2, 3, 4])

# Predict button
if st.button("🚀 Calculate Price & Construction Cost", type="primary"):
    # Make prediction based on selected model
    prediction = model_trainer.predict(area, rooms, bathrooms, age, model_choice)
    
    # Apply adjustments
    adjusted_price = prediction * (1 + location_premium/100) * CONDITION_MULTIPLIER[condition_factor]
    
    # Apply country multiplier
    final_price = adjusted_price * PRICE_MULTIPLIER[country]
    currency = CURRENCY_MAP[country]
    
    # Calculate construction cost
    covered_area_sqft = (area * covered_area_percentage / 100) * floors
    construction_cost_rate = CONSTRUCTION_COST_PER_SQFT[country][construction_quality]
    total_construction_cost = covered_area_sqft * construction_cost_rate
    
    # Total cost (land + construction)
    total_cost = final_price + total_construction_cost
    
    # Display results
    st.markdown(f'<div class="price-box"><h2>🏠 Total Project Cost: {currency} {total_cost:,.0f}</h2></div>', unsafe_allow_html=True)
    
    # Breakdown
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f'<div class="cost-box"><h3>🌍 Land/Property Price</h3><h2>{currency} {final_price:,.0f}</h2></div>', unsafe_allow_html=True)
        if country in ["Pakistan", "India"]:
            st.info(f"📏 Area: {area_input} {area_unit} ({area:,.0f} sq ft)")
        else:
            st.info(f"📏 Area: {area:,.0f} sq ft")
    
    with col2:
        st.markdown(f'<div class="cost-box"><h3>🏗️ Construction Cost</h3><h2>{currency} {total_construction_cost:,.0f}</h2></div>', unsafe_allow_html=True)
        st.info(f"🏠 Covered Area: {covered_area_sqft:,.0f} sq ft")
        st.info(f"💰 Rate: {currency} {construction_cost_rate:,.0f} per sq ft")
    
    # Additional metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        price_per_sqft = final_price / area
        st.metric("💵 Land Price per Sq Ft", f"{currency} {price_per_sqft:.2f}")
    with col2:
        total_cost_per_sqft = total_cost / area
        st.metric("💰 Total Cost per Sq Ft", f"{currency} {total_cost_per_sqft:.2f}")
    with col3:
        st.metric("🤖 Model Used", model_choice)
    with col4:
        confidence = ModelConfidence.get_model_confidence(model_choice, model_scores[model_choice])
        st.metric("📊 Confidence", confidence)

# Visualization section
st.subheader("📊 Data Analysis")

tab1, tab2, tab3 = st.tabs(["📊 Price Analysis", "🏠 Sample Data", "🌍 Country Comparison"])

with tab1:
    # Create scatter plot
    sample_data, currency = process_data_for_display(df, country, PRICE_MULTIPLIER, CURRENCY_MAP)
    
    fig = px.scatter(sample_data, x='Area', y='Price', 
                    title=f"House Prices in {country}",
                    labels={'Price': f'Price ({currency})', 'Area': 'Area (sq ft)'},
                    trendline="ols")
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    # Display sample data
    display_data, currency = process_data_for_display(df, country, PRICE_MULTIPLIER, CURRENCY_MAP)
    st.dataframe(display_data, use_container_width=True)

with tab3:
    # Country comparison
    sample_price = 100000
    comparison_data = []
    
    for c, multiplier in PRICE_MULTIPLIER.items():
        comparison_data.append({
            'Country': c,
            'Price': sample_price * multiplier,
            'Currency': CURRENCY_MAP[c]
        })
    
    comparison_df = pd.DataFrame(comparison_data)
    
    fig_bar = px.bar(comparison_df, x='Country', y='Price',
                    title="Price Comparison Across Countries (Sample House)",
                    color='Country')
    st.plotly_chart(fig_bar, use_container_width=True)

# Footer
st.markdown("---")

# Unit conversion info
with st.expander("📏 Unit Conversions (Pakistan/India)"):
    st.write("**1 Marla = 272.25 Square Feet**")
    st.write("**1 Kanal = 20 Marla = 5,445 Square Feet**")
    st.write("**1 Killa = 43,560 Square Feet**")
    st.write("**Construction Cost varies by quality:**")
    st.write("- Basic: Simple finishing, basic materials")
    st.write("- Standard: Good quality materials, moderate finishing")
    st.write("- Premium: High quality materials, good finishing")
    st.write("- Luxury: Top quality materials, premium finishing")

# Model info
with st.expander("🤖 Model Information"):
    st.write("**Linear Regression:** Simple and fast, good for basic predictions")
    st.write("**Random Forest:** More accurate, considers complex relationships between features")
    st.write("**Features used:** Area, Bedrooms, Bathrooms, House Age, Location Premium, Condition")
