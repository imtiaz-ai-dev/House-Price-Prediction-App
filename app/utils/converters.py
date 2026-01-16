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


def process_data_for_display(df, country, price_multiplier, currency_map):
    """Process dataframe for display with country-specific pricing"""
    display_data = df.copy()
    display_data['Price'] = display_data['Price'] * price_multiplier[country]
    display_data['Currency'] = currency_map[country]
    return display_data, currency_map[country]
