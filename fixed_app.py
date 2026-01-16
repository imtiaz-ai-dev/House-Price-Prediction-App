import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor

# Page config
st.set_page_config(page_title=" House Price Calculator", page_icon="🏠", layout="wide")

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
country = st.selectbox("🌍 Select Country", ["Pakistan", "India", "USA", "UK", "Canada", "Australia"])

# Area unit selection based on country
if country in ["Pakistan", "India"]:
    area_unit = st.selectbox("📏 Area Unit", ["Marla", "Kanal", "Square Feet", "Killa"])
else:
    area_unit = "Square Feet"
    st.info(f"Area unit for {country}: Square Feet")

# Currency and multiplier mapping
currency_map = {
    "Pakistan": "PKR",
    "India": "INR", 
    "USA": "USD",
    "UK": "GBP",
    "Canada": "CAD",
    "Australia": "AUD"
}

# Price multipliers based on market research and economic factors
price_multiplier = {
    "Pakistan": 1,      # Base currency (PKR)
    "India": 1.2,       # 20% higher than Pakistan
    "USA": 15,          # USD conversion factor
    "UK": 18,           # GBP conversion factor
    "Canada": 12,       # CAD conversion factor
    "Australia": 14     # AUD conversion factor
}

# Construction cost per sq ft based on country
construction_cost_per_sqft = {
    "Pakistan": {"Basic": 1500, "Standard": 2500, "Premium": 4000, "Luxury": 6000},
    "India": {"Basic": 1800, "Standard": 3000, "Premium": 4800, "Luxury": 7200},
    "USA": {"Basic": 150, "Standard": 250, "Premium": 400, "Luxury": 600},
    "UK": {"Basic": 120, "Standard": 200, "Premium": 320, "Luxury": 480},
    "Canada": {"Basic": 130, "Standard": 220, "Premium": 350, "Luxury": 520},
    "Australia": {"Basic": 140, "Standard": 230, "Premium": 370, "Luxury": 550}
}

# Unit conversion functions
def convert_to_sqft(area, unit):
    """Convert area from various units to square feet with validation"""
    if area is None or area <= 0:
        raise ValueError("Area must be a positive number")
    
    if unit == "Marla":
        return area * 272.25  # 1 marla = 272.25 sq ft
    elif unit == "Kanal":
        return area * 5445    # 1 kanal = 20 marla = 5445 sq ft
    elif unit == "Killa":
        return area * 43560   # 1 killa = 43560 sq ft
    elif unit == "Square Feet":
        return area
    else:
        raise ValueError(f"Unknown unit: {unit}")

# Model selection
model_choice = st.sidebar.selectbox("🤖 Choose Model", ["Linear Regression", "Random Forest"])

# Enhanced dataset
data = {
    'Area': [1000, 1500, 2000, 2500, 3000, 3500, 1200, 1800, 2200, 2800, 1600, 2400],
    'Rooms': [2, 3, 3, 4, 4, 5, 2, 3, 4, 4, 3, 4],
    'Bathrooms': [1, 2, 2, 3, 3, 4, 1, 2, 3, 3, 2, 3],
    'Age': [5, 10, 15, 8, 12, 20, 25, 18, 6, 14, 9, 11],
    'Price': [50000, 75000, 100000, 125000, 150000, 175000, 60000, 90000, 110000, 140000, 80000, 120000]
}

df = pd.DataFrame(data)

# Train models
lr_model = LinearRegression()
rf_model = RandomForestRegressor(n_estimators=50, random_state=42)

X = df[['Area', 'Rooms', 'Bathrooms', 'Age']]
y = df['Price']

lr_model.fit(X, y)
rf_model.fit(X, y)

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
    condition_factor = st.selectbox("🏠 House Condition", ["Poor", "Average", "Good", "Excellent"])
with col3:
    construction_quality = st.selectbox("🏗️ Construction Quality", ["Basic", "Standard", "Premium", "Luxury"])

# Construction details
st.subheader("🛠️ Construction Calculator")
col1, col2 = st.columns(2)
with col1:
    covered_area_percentage = st.slider("🏠 Covered Area (%)", min_value=30, max_value=80, value=50)
with col2:
    floors = st.selectbox("🏢 Number of Floors", [1, 2, 3, 4])

# Calculate model accuracy for confidence display
from sklearn.metrics import r2_score

# Calculate R² scores for confidence levels
lr_predictions = lr_model.predict(X)
rf_predictions = rf_model.predict(X)

lr_r2 = r2_score(y, lr_predictions)
rf_r2 = r2_score(y, rf_predictions)

# Function to get actual confidence based on model performance
def get_model_confidence(model_choice):
    if model_choice == "Random Forest":
        if rf_r2 > 0.9:
            return "Very High"
        elif rf_r2 > 0.8:
            return "High"
        elif rf_r2 > 0.7:
            return "Medium"
        else:
            return "Low"
    else:  # Linear Regression
        if lr_r2 > 0.9:
            return "Very High"
        elif lr_r2 > 0.8:
            return "High"
        elif lr_r2 > 0.7:
            return "Medium"
        else:
            return "Low"

condition_multiplier = {"Poor": 0.8, "Average": 1.0, "Good": 1.15, "Excellent": 1.3}

# Predict button
if st.button("🚀 Calculate Price & Construction Cost", type="primary"):
    # Make prediction based on selected model
    input_data = [[area, rooms, bathrooms, age]]
    
    if model_choice == "Linear Regression":
        prediction = lr_model.predict(input_data)[0]
    else:
        prediction = rf_model.predict(input_data)[0]
    
    # Apply adjustments
    adjusted_price = prediction * (1 + location_premium/100) * condition_multiplier[condition_factor]
    
    # Apply country multiplier
    final_price = adjusted_price * price_multiplier[country]
    currency = currency_map[country]
    
    # Calculate construction cost
    covered_area_sqft = (area * covered_area_percentage / 100) * floors
    construction_cost_rate = construction_cost_per_sqft[country][construction_quality]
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
        confidence = get_model_confidence(model_choice)
        st.metric("📊 Confidence", confidence)

# Visualization section
st.subheader("📊 Data Analysis")

tab1, tab2, tab3 = st.tabs(["📊 Price Analysis", "🏠 Sample Data", "🌍 Country Comparison"])

# Function to process data for visualization (reduces code duplication)
def process_data_for_display(df, country):
    """Process dataframe for display with country-specific pricing"""
    display_data = df.copy()
    display_data['Price'] = display_data['Price'] * price_multiplier[country]
    display_data['Currency'] = currency_map[country]
    return display_data, currency_map[country]

with tab1:
    # Create scatter plot
    sample_data, currency = process_data_for_display(df, country)
    
    fig = px.scatter(sample_data, x='Area', y='Price', 
                    title=f"House Prices in {country}",
                    labels={'Price': f'Price ({currency})', 'Area': 'Area (sq ft)'},
                    trendline="ols")
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    # Display sample data
    display_data, currency = process_data_for_display(df, country)
    st.dataframe(display_data, use_container_width=True)

with tab3:
    # Country comparison
    sample_price = 100000
    comparison_data = []
    
    for c, multiplier in price_multiplier.items():
        comparison_data.append({
            'Country': c,
            'Price': sample_price * multiplier,
            'Currency': currency_map[c]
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