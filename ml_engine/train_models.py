"""
Script to train and evaluate ML models
Can be run standalone or as part of the pipeline
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.ml_service import MLService

def generate_sample_data(n_days=365):
    """Generate sample sales data for testing"""
    dates = pd.date_range(start='2023-01-01', periods=n_days, freq='D')
    
    # Generate realistic sales data with trends and seasonality
    np.random.seed(42)
    base_revenue = 1000
    trend = np.linspace(0, 500, n_days)
    seasonality = 200 * np.sin(2 * np.pi * np.arange(n_days) / 365.25)
    noise = np.random.normal(0, 100, n_days)
    
    revenue = base_revenue + trend + seasonality + noise
    revenue = np.maximum(revenue, 100)  # Ensure positive values
    
    # Generate related quantities and prices
    price = np.random.uniform(10, 100, n_days)
    quantity = (revenue / price).astype(int)
    quantity = np.maximum(quantity, 1)
    
    df = pd.DataFrame({
        'date': dates,
        'product_id': np.random.choice(['P001', 'P002', 'P003', 'P004', 'P005'], n_days),
        'product_name': np.random.choice(['Product A', 'Product B', 'Product C', 'Product D', 'Product E'], n_days),
        'category': np.random.choice(['Electronics', 'Clothing', 'Food', 'Books'], n_days),
        'quantity': quantity,
        'price': price,
        'revenue': revenue
    })
    
    return df

def main():
    """Main training script"""
    print("=" * 50)
    print("E-Sales Predictor - Model Training")
    print("=" * 50)
    
    # Generate or load data
    print("\n1. Loading data...")
    data_file = "data/sample_sales.csv"
    
    if os.path.exists(data_file):
        df = pd.read_csv(data_file)
        df['date'] = pd.to_datetime(df['date'])
        print(f"   Loaded {len(df)} records from {data_file}")
    else:
        print("   Generating sample data...")
        df = generate_sample_data(365)
        os.makedirs("data", exist_ok=True)
        df.to_csv(data_file, index=False)
        print(f"   Generated {len(df)} records and saved to {data_file}")
    
    # Initialize ML service
    print("\n2. Initializing ML Service...")
    ml_service = MLService()
    
    # Compare models
    print("\n3. Training and comparing models...")
    comparison = ml_service.compare_models(df)
    
    print("\n" + "=" * 50)
    print("Model Comparison Results")
    print("=" * 50)
    
    for model_name, metrics in comparison.items():
        print(f"\n{model_name.upper()}:")
        if 'error' in metrics:
            print(f"  Error: {metrics['error']}")
        else:
            print(f"  RMSE: {metrics.get('rmse', 'N/A'):.2f}")
            print(f"  MAE:  {metrics.get('mae', 'N/A'):.2f}")
            if metrics.get('r2') is not None:
                print(f"  R²:   {metrics.get('r2', 'N/A'):.4f}")
    
    # Generate sample predictions
    print("\n" + "=" * 50)
    print("Generating Sample Predictions")
    print("=" * 50)
    
    for model_type in ['linear', 'random_forest', 'xgboost']:
        try:
            print(f"\n{model_type.upper()} - 30 day forecast:")
            result = ml_service.predict(df, model_type=model_type, forecast_days=30)
            predictions = result['predictions']
            
            total_predicted = sum(p['predicted_revenue'] for p in predictions)
            print(f"  Total predicted revenue: ${total_predicted:,.2f}")
            print(f"  Average daily revenue: ${total_predicted/30:,.2f}")
        except Exception as e:
            print(f"  Error: {str(e)}")
    
    print("\n" + "=" * 50)
    print("Training completed!")
    print("=" * 50)

if __name__ == "__main__":
    main()

