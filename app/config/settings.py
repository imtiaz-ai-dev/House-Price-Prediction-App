# Currency and Price Multiplier Configuration

# Currency mapping for each country
CURRENCY_MAP = {
    "Pakistan": "PKR",
    "India": "INR", 
    "USA": "USD",
    "UK": "GBP",
    "Canada": "CAD",
    "Australia": "AUD"
}

# Price multipliers based on market research and economic factors
PRICE_MULTIPLIER = {
    "Pakistan": 1,      # Base currency (PKR)
    "India": 1.2,       # 20% higher than Pakistan
    "USA": 15,          # USD conversion factor
    "UK": 18,           # GBP conversion factor
    "Canada": 12,       # CAD conversion factor
    "Australia": 14     # AUD conversion factor
}

# Construction cost per sq ft based on country
CONSTRUCTION_COST_PER_SQFT = {
    "Pakistan": {"Basic": 1500, "Standard": 2500, "Premium": 4000, "Luxury": 6000},
    "India": {"Basic": 1800, "Standard": 3000, "Premium": 4800, "Luxury": 7200},
    "USA": {"Basic": 150, "Standard": 250, "Premium": 400, "Luxury": 600},
    "UK": {"Basic": 120, "Standard": 200, "Premium": 320, "Luxury": 480},
    "Canada": {"Basic": 130, "Standard": 220, "Premium": 350, "Luxury": 520},
    "Australia": {"Basic": 140, "Standard": 230, "Premium": 370, "Luxury": 550}
}

# Condition multipliers
CONDITION_MULTIPLIER = {
    "Poor": 0.8, 
    "Average": 1.0, 
    "Good": 1.15, 
    "Excellent": 1.3
}

# Country list
COUNTRIES = ["Pakistan", "India", "USA", "UK", "Canada", "Australia"]

# Area units for Pakistan and India
AREA_UNITS_SUBCONTINENT = ["Marla", "Kanal", "Square Feet", "Killa"]

# Model options
MODEL_OPTIONS = ["Linear Regression", "Random Forest"]

# Construction quality options
QUALITY_OPTIONS = ["Basic", "Standard", "Premium", "Luxury"]

# House condition options
CONDITION_OPTIONS = ["Poor", "Average", "Good", "Excellent"]
