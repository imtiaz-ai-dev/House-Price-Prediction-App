# Model training and management

import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score


class ModelTrainer:
    """Manage model training and predictions"""
    
    def __init__(self):
        # Enhanced dataset
        self.data = {
            'Area': [1000, 1500, 2000, 2500, 3000, 3500, 1200, 1800, 2200, 2800, 1600, 2400],
            'Rooms': [2, 3, 3, 4, 4, 5, 2, 3, 4, 4, 3, 4],
            'Bathrooms': [1, 2, 2, 3, 3, 4, 1, 2, 3, 3, 2, 3],
            'Age': [5, 10, 15, 8, 12, 20, 25, 18, 6, 14, 9, 11],
            'Price': [50000, 75000, 100000, 125000, 150000, 175000, 60000, 90000, 110000, 140000, 80000, 120000]
        }
        
        self.df = pd.DataFrame(self.data)
        
        # Initialize models
        self.lr_model = LinearRegression()
        self.rf_model = RandomForestRegressor(n_estimators=50, random_state=42)
        
        # Prepare training data
        self.X = self.df[['Area', 'Rooms', 'Bathrooms', 'Age']]
        self.y = self.df['Price']
        
        # Train models
        self.train_models()
    
    def train_models(self):
        """Train both Linear Regression and Random Forest models"""
        self.lr_model.fit(self.X, self.y)
        self.rf_model.fit(self.X, self.y)
    
    def get_model_scores(self):
        """Get R² scores for both models"""
        lr_predictions = self.lr_model.predict(self.X)
        rf_predictions = self.rf_model.predict(self.X)
        
        lr_r2 = r2_score(self.y, lr_predictions)
        rf_r2 = r2_score(self.y, rf_predictions)
        
        return {"Linear Regression": lr_r2, "Random Forest": rf_r2}
    
    def predict(self, area, rooms, bathrooms, age, model_choice="Random Forest"):
        """Make a prediction using the selected model"""
        input_data = [[area, rooms, bathrooms, age]]
        
        if model_choice == "Linear Regression":
            prediction = self.lr_model.predict(input_data)[0]
        else:
            prediction = self.rf_model.predict(input_data)[0]
        
        return prediction
    
    def get_dataframe(self):
        """Return the training dataframe"""
        return self.df
