"""
Machine Learning Service
Handles model training and predictions
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Any
import warnings
warnings.filterwarnings('ignore')

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
import xgboost as xgb

try:
    from statsmodels.tsa.arima.model import ARIMA
    ARIMA_AVAILABLE = True
except ImportError:
    ARIMA_AVAILABLE = False
    print("Warning: statsmodels not available. ARIMA model will not work.")

class MLService:
    """Service for machine learning operations"""
    
    def __init__(self):
        self.models = {}
    
    def prepare_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Prepare features from sales data"""
        df = df.copy()
        df['date'] = pd.to_datetime(df['date'])
        df = df.sort_values('date')
        
        # Create time-based features
        df['day_of_week'] = df['date'].dt.dayofweek
        df['day_of_month'] = df['date'].dt.day
        df['month'] = df['date'].dt.month
        df['year'] = df['date'].dt.year
        df['week_of_year'] = df['date'].dt.isocalendar().week
        
        # Create lag features
        df['revenue_lag1'] = df['revenue'].shift(1)
        df['revenue_lag7'] = df['revenue'].shift(7)
        df['revenue_lag30'] = df['revenue'].shift(30)
        
        # Rolling statistics
        df['revenue_rolling_mean_7'] = df['revenue'].rolling(window=7).mean()
        df['revenue_rolling_mean_30'] = df['revenue'].rolling(window=30).mean()
        df['revenue_rolling_std_7'] = df['revenue'].rolling(window=7).std()
        
        # Fill NaN values
        df = df.bfill().fillna(0)
        
        return df
    
    def train_linear_regression(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Train linear regression model"""
        df_features = self.prepare_features(df)
        
        # Select features
        feature_cols = [
            'day_of_week', 'day_of_month', 'month', 'year', 'week_of_year',
            'revenue_lag1', 'revenue_lag7', 'revenue_lag30',
            'revenue_rolling_mean_7', 'revenue_rolling_mean_30',
            'revenue_rolling_std_7', 'price', 'quantity'
        ]
        
        X = df_features[feature_cols].values
        y = df_features['revenue'].values
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, shuffle=False
        )
        
        # Train model
        model = LinearRegression()
        model.fit(X_train, y_train)
        
        # Predictions
        y_pred = model.predict(X_test)
        
        # Metrics
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        mae = mean_absolute_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
        self.models['linear'] = model
        
        return {
            'model': model,
            'metrics': {
                'rmse': float(rmse),
                'mae': float(mae),
                'r2': float(r2)
            },
            'feature_cols': feature_cols
        }
    
    def train_random_forest(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Train random forest model"""
        df_features = self.prepare_features(df)
        
        feature_cols = [
            'day_of_week', 'day_of_month', 'month', 'year', 'week_of_year',
            'revenue_lag1', 'revenue_lag7', 'revenue_lag30',
            'revenue_rolling_mean_7', 'revenue_rolling_mean_30',
            'revenue_rolling_std_7', 'price', 'quantity'
        ]
        
        X = df_features[feature_cols].values
        y = df_features['revenue'].values
        
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, shuffle=False
        )
        
        model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
        model.fit(X_train, y_train)
        
        y_pred = model.predict(X_test)
        
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        mae = mean_absolute_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
        self.models['random_forest'] = model
        
        return {
            'model': model,
            'metrics': {
                'rmse': float(rmse),
                'mae': float(mae),
                'r2': float(r2)
            },
            'feature_cols': feature_cols
        }
    
    def train_xgboost(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Train XGBoost model"""
        df_features = self.prepare_features(df)
        
        feature_cols = [
            'day_of_week', 'day_of_month', 'month', 'year', 'week_of_year',
            'revenue_lag1', 'revenue_lag7', 'revenue_lag30',
            'revenue_rolling_mean_7', 'revenue_rolling_mean_30',
            'revenue_rolling_std_7', 'price', 'quantity'
        ]
        
        X = df_features[feature_cols].values
        y = df_features['revenue'].values
        
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, shuffle=False
        )
        
        model = xgb.XGBRegressor(n_estimators=100, random_state=42, n_jobs=-1)
        model.fit(X_train, y_train)
        
        y_pred = model.predict(X_test)
        
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        mae = mean_absolute_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
        self.models['xgboost'] = model
        
        return {
            'model': model,
            'metrics': {
                'rmse': float(rmse),
                'mae': float(mae),
                'r2': float(r2)
            },
            'feature_cols': feature_cols
        }
    
    def train_arima(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Train ARIMA model"""
        if not ARIMA_AVAILABLE:
            raise ValueError("ARIMA model requires statsmodels library")
        
        df = df.copy()
        df['date'] = pd.to_datetime(df['date'])
        df = df.sort_values('date')
        
        # Use revenue as time series
        revenue_series = df['revenue'].values
        
        # Split data
        split_idx = int(len(revenue_series) * 0.8)
        train_data = revenue_series[:split_idx]
        test_data = revenue_series[split_idx:]
        
        # Fit ARIMA model (auto-select order)
        try:
            model = ARIMA(train_data, order=(1, 1, 1))
            fitted_model = model.fit()
            
            # Forecast
            forecast = fitted_model.forecast(steps=len(test_data))
            
            # Metrics
            rmse = np.sqrt(mean_squared_error(test_data, forecast))
            mae = mean_absolute_error(test_data, forecast)
            
            self.models['arima'] = fitted_model
            
            return {
                'model': fitted_model,
                'metrics': {
                    'rmse': float(rmse),
                    'mae': float(mae),
                    'r2': None  # ARIMA doesn't have R2
                },
                'feature_cols': None
            }
        except Exception as e:
            # Fallback to simpler model
            model = ARIMA(train_data, order=(1, 0, 0))
            fitted_model = model.fit()
            forecast = fitted_model.forecast(steps=len(test_data))
            
            rmse = np.sqrt(mean_squared_error(test_data, forecast))
            mae = mean_absolute_error(test_data, forecast)
            
            self.models['arima'] = fitted_model
            
            return {
                'model': fitted_model,
                'metrics': {
                    'rmse': float(rmse),
                    'mae': float(mae),
                    'r2': None
                },
                'feature_cols': None
            }
    
    def predict(self, df: pd.DataFrame, model_type: str, forecast_days: int) -> Dict[str, Any]:
        """Generate predictions using specified model"""
        if model_type not in ['linear', 'random_forest', 'xgboost', 'arima']:
            raise ValueError(f"Unknown model type: {model_type}")
        
        # Train model if not already trained
        if model_type not in self.models:
            if model_type == 'linear':
                self.train_linear_regression(df)
            elif model_type == 'random_forest':
                self.train_random_forest(df)
            elif model_type == 'xgboost':
                self.train_xgboost(df)
            elif model_type == 'arima':
                self.train_arima(df)
        
        # Generate predictions
        predictions = []
        last_date = pd.to_datetime(df['date']).max()
        
        if model_type == 'arima':
            # ARIMA time series prediction
            revenue_series = df['revenue'].values
            model = self.models['arima']
            forecast = model.forecast(steps=forecast_days)
            
            for i, pred_value in enumerate(forecast):
                pred_date = last_date + timedelta(days=i+1)
                predictions.append({
                    'date': pred_date.isoformat(),
                    'predicted_revenue': float(pred_value),
                    'predicted_quantity': None  # ARIMA doesn't predict quantity
                })
        else:
            # Feature-based models
            df_features = self.prepare_features(df)
            model_info = {
                'linear': self.train_linear_regression(df),
                'random_forest': self.train_random_forest(df),
                'xgboost': self.train_xgboost(df)
            }[model_type]
            
            model = model_info['model']
            feature_cols = model_info['feature_cols']
            
            # Get last row for initial features
            last_row = df_features.iloc[-1]
            
            for i in range(forecast_days):
                pred_date = last_date + timedelta(days=i+1)
                
                # Create features for future date
                future_features = last_row[feature_cols].copy()
                future_features['day_of_week'] = pred_date.dayofweek
                future_features['day_of_month'] = pred_date.day
                future_features['month'] = pred_date.month
                future_features['year'] = pred_date.year
                future_features['week_of_year'] = pred_date.isocalendar().week
                
                # Predict
                X_pred = future_features.values.reshape(1, -1)
                pred_revenue = model.predict(X_pred)[0]
                
                predictions.append({
                    'date': pred_date.isoformat(),
                    'predicted_revenue': float(pred_revenue),
                    'predicted_quantity': None
                })
                
                # Update lag features for next prediction
                last_row['revenue_lag1'] = pred_revenue
                if i >= 6:
                    last_row['revenue_lag7'] = predictions[i-6]['predicted_revenue']
                if i >= 29:
                    last_row['revenue_lag30'] = predictions[i-29]['predicted_revenue']
        
        return {
            'predictions': predictions,
            'metrics': model_info.get('metrics', {}) if model_type != 'arima' else {}
        }
    
    def compare_models(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Compare performance of all models"""
        results = {}
        
        # Train and evaluate each model
        for model_type in ['linear', 'random_forest', 'xgboost']:
            try:
                if model_type == 'linear':
                    result = self.train_linear_regression(df)
                elif model_type == 'random_forest':
                    result = self.train_random_forest(df)
                elif model_type == 'xgboost':
                    result = self.train_xgboost(df)
                
                results[model_type] = result['metrics']
            except Exception as e:
                results[model_type] = {'error': str(e)}
        
        # ARIMA comparison
        if ARIMA_AVAILABLE:
            try:
                result = self.train_arima(df)
                results['arima'] = result['metrics']
            except Exception as e:
                results['arima'] = {'error': str(e)}
        
        return results

