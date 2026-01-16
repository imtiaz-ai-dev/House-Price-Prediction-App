# Analysis utilities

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
            "roi_percentage": roi_percentage
        }
    
    @staticmethod
    def calculate_monthly_emi(principal, annual_rate, tenure_years):
        """Calculate monthly EMI (Equated Monthly Installment)"""
        monthly_rate = annual_rate / 100 / 12
        tenure_months = tenure_years * 12
        
        if monthly_rate == 0:
            emi = principal / tenure_months
        else:
            emi = principal * (monthly_rate * (1 + monthly_rate) ** tenure_months) / \
                  ((1 + monthly_rate) ** tenure_months - 1)
        
        total_amount = emi * tenure_months
        total_interest = total_amount - principal
        
        return {
            "monthly_emi": emi,
            "total_amount": total_amount,
            "total_interest": total_interest
        }


class ModelConfidence:
    """Model confidence assessment utilities"""
    
    @staticmethod
    def get_model_confidence(model_choice, r2_score):
        """Determine confidence level based on R² score"""
        if r2_score > 0.9:
            return "Very High"
        elif r2_score > 0.8:
            return "High"
        elif r2_score > 0.7:
            return "Medium"
        else:
            return "Low"
