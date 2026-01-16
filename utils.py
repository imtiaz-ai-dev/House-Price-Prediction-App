import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from sklearn.metrics import mean_absolute_error, r2_score

class PriceAnalyzer:
    """Advanced price analysis utilities"""
    
    @staticmethod
    def calculate_confidence_interval(predictions, confidence=0.95):
        """Calculate confidence interval for predictions"""
        std_pred = np.std(predictions)
        z_score = 1.96 if confidence == 0.95 else 2.576  # 99% confidence
        mean_pred = np.mean(predictions)
        
        lower_bound = mean_pred - z_score * std_pred
        upper_bound = mean_pred + z_score * std_pred
        
        return lower_bound, upper_bound, std_pred
    
    @staticmethod
    def calculate_price_per_sqft(price, area):
        """Calculate price per square foot"""
        return price / area if area > 0 else 0
    
    @staticmethod
    def market_position_analysis(property_price, comparable_prices):
        """Analyze market position of a property"""
        avg_price = np.mean(comparable_prices)
        percentile = (np.sum(comparable_prices < property_price) / len(comparable_prices)) * 100
        
        position = "Premium" if percentile > 75 else "Above Average" if percentile > 50 else "Below Average"
        
        return {
            "position": position,
            "percentile": percentile,
            "vs_average": ((property_price / avg_price) - 1) * 100
        }

class InvestmentCalculator:
    """Real estate investment analysis tools"""
    
    @staticmethod
    def calculate_roi(initial_investment, annual_appreciation, rental_yield, holding_period):
        """Calculate comprehensive ROI including appreciation and rental income"""
        future_value = initial_investment * (1 + annual_appreciation/100) ** holding_period
        total_rental_income = initial_investment * (rental_yield/100) * holding_period
        total_return = future_value + total_rental_income - initial_investment
        roi_percentage = (total_return / initial_investment) * 100
        
        return {
            "future_value": future_value,
            "total_rental_income": total_rental_income,
            "total_return": total_return,
            "roi_percentage": roi_percentage,
            "annual_roi": roi_percentage / holding_period
        }
    
    @staticmethod
    def calculate_cash_flow(property_price, down_payment_percent, interest_rate, 
                          loan_term_years, monthly_rent, monthly_expenses):
        """Calculate monthly cash flow"""
        down_payment = property_price * (down_payment_percent / 100)
        loan_amount = property_price - down_payment
        
        # Monthly mortgage payment calculation
        monthly_rate = interest_rate / 100 / 12
        num_payments = loan_term_years * 12
        
        if monthly_rate > 0:
            monthly_payment = loan_amount * (monthly_rate * (1 + monthly_rate)**num_payments) / \
                            ((1 + monthly_rate)**num_payments - 1)
        else:
            monthly_payment = loan_amount / num_payments
        
        monthly_cash_flow = monthly_rent - monthly_payment - monthly_expenses
        
        return {
            "monthly_payment": monthly_payment,
            "monthly_cash_flow": monthly_cash_flow,
            "annual_cash_flow": monthly_cash_flow * 12,
            "cash_on_cash_return": (monthly_cash_flow * 12 / down_payment) * 100 if down_payment > 0 else 0
        }

class MarketTrendAnalyzer:
    """Market trend analysis utilities"""
    
    @staticmethod
    def generate_market_data(start_date, end_date, base_value=100, volatility=0.02):
        """Generate realistic market trend data"""
        dates = pd.date_range(start=start_date, end=end_date, freq='M')
        
        # Generate realistic market movements
        returns = np.random.normal(0.005, volatility, len(dates))  # Monthly returns
        market_values = base_value * np.cumprod(1 + returns)
        
        return pd.DataFrame({
            'Date': dates,
            'Market_Index': market_values,
            'Monthly_Return': np.concatenate([[0], np.diff(market_values) / market_values[:-1] * 100])
        })
    
    @staticmethod
    def calculate_market_metrics(market_data):
        """Calculate key market metrics"""
        current_value = market_data['Market_Index'].iloc[-1]
        start_value = market_data['Market_Index'].iloc[0]
        
        # Calculate various period returns
        total_return = ((current_value / start_value) - 1) * 100
        
        # Volatility (annualized)
        monthly_returns = market_data['Market_Index'].pct_change().dropna()
        volatility = monthly_returns.std() * np.sqrt(12) * 100
        
        # Trend analysis
        recent_trend = market_data['Market_Index'].iloc[-6:].pct_change().mean() * 100
        
        return {
            "total_return": total_return,
            "annualized_volatility": volatility,
            "recent_trend": recent_trend,
            "current_index": current_value
        }

class PropertyComparator:
    """Property comparison and analysis tools"""
    
    @staticmethod
    def generate_comparable_properties(base_property, num_comparables=5, variation_range=0.2):
        """Generate comparable properties with realistic variations"""
        comparables = []
        
        for i in range(num_comparables):
            # Add realistic variations to each feature
            comparable = {}
            for feature, value in base_property.items():
                if feature in ['Area', 'Age']:
                    # Continuous features with normal variation
                    variation = np.random.uniform(-variation_range, variation_range)
                    comparable[feature] = max(1, value * (1 + variation))
                elif feature in ['Rooms', 'Bathrooms']:
                    # Discrete features with limited variation
                    comparable[feature] = max(1, value + np.random.choice([-1, 0, 1]))
                elif feature == 'Location_Score':
                    # Location score with smaller variation
                    variation = np.random.uniform(-0.5, 0.5)
                    comparable[feature] = max(1, min(10, value + variation))
                else:
                    comparable[feature] = value
            
            comparable['Property_ID'] = f"Comparable_{i+1}"
            comparables.append(comparable)
        
        return comparables
    
    @staticmethod
    def calculate_adjustment_factors(property_features, comparable_features):
        """Calculate price adjustment factors based on feature differences"""
        adjustments = {}
        
        # Define adjustment rates per feature
        adjustment_rates = {
            'Area': 100,  # $ per sqft difference
            'Rooms': 15000,  # $ per room difference
            'Bathrooms': 20000,  # $ per bathroom difference
            'Age': -2000,  # $ per year older
            'Location_Score': 25000  # $ per point difference
        }
        
        total_adjustment = 0
        for feature, rate in adjustment_rates.items():
            if feature in property_features and feature in comparable_features:
                diff = property_features[feature] - comparable_features[feature]
                adjustment = diff * rate
                adjustments[feature] = adjustment
                total_adjustment += adjustment
        
        return adjustments, total_adjustment

def format_currency(amount):
    """Format number as currency"""
    return f"${amount:,.0f}"

def format_percentage(percentage, decimals=1):
    """Format number as percentage"""
    return f"{percentage:.{decimals}f}%"

def calculate_model_accuracy_metrics(y_true, y_pred):
    """Calculate comprehensive model accuracy metrics"""
    return {
        'r2_score': r2_score(y_true, y_pred),
        'mae': mean_absolute_error(y_true, y_pred),
        'rmse': np.sqrt(np.mean((y_true - y_pred) ** 2)),
        'mape': np.mean(np.abs((y_true - y_pred) / y_true)) * 100,
        'accuracy_within_10_percent': np.mean(np.abs((y_true - y_pred) / y_true) <= 0.1) * 100
    }