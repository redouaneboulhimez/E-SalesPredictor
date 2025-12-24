"""
Generate sample sales data for testing and demonstration
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def generate_sample_data(n_days=365, output_file="data/sample_sales.csv"):
    """Generate realistic sample sales data"""
    
    print(f"Generating {n_days} days of sample sales data...")
    
    # Date range
    start_date = datetime(2023, 1, 1)
    dates = pd.date_range(start=start_date, periods=n_days, freq='D')
    
    # Products
    products = [
        {'id': 'P001', 'name': 'Laptop Pro', 'category': 'Electronics', 'base_price': 899.99},
        {'id': 'P002', 'name': 'Wireless Headphones', 'category': 'Electronics', 'base_price': 79.99},
        {'id': 'P003', 'name': 'Running Shoes', 'category': 'Clothing', 'base_price': 129.99},
        {'id': 'P004', 'name': 'Coffee Maker', 'category': 'Electronics', 'base_price': 149.99},
        {'id': 'P005', 'name': 'Book Collection', 'category': 'Books', 'base_price': 29.99},
        {'id': 'P006', 'name': 'Smartphone', 'category': 'Electronics', 'base_price': 599.99},
        {'id': 'P007', 'name': 'Winter Jacket', 'category': 'Clothing', 'base_price': 199.99},
        {'id': 'P008', 'name': 'Tablet', 'category': 'Electronics', 'base_price': 399.99},
    ]
    
    np.random.seed(42)
    records = []
    
    for date in dates:
        # Generate 5-20 sales per day
        n_sales = np.random.randint(5, 21)
        
        # Weekend effect (fewer sales on weekends)
        if date.weekday() >= 5:  # Saturday or Sunday
            n_sales = int(n_sales * 0.7)
        
        # Seasonal effect (higher sales in December)
        if date.month == 12:
            n_sales = int(n_sales * 1.5)
        
        for _ in range(n_sales):
            product = np.random.choice(products)
            
            # Price variation (±20%)
            price_variation = np.random.uniform(0.8, 1.2)
            price = product['base_price'] * price_variation
            
            # Quantity (usually 1, sometimes more)
            quantity = np.random.choice([1, 1, 1, 1, 2, 3], p=[0.7, 0.1, 0.1, 0.05, 0.03, 0.02])
            
            # Trend: gradual increase over time
            trend_factor = 1 + (date - start_date).days / (n_days * 2)
            
            # Seasonality: weekly and monthly patterns
            weekly_pattern = 1 + 0.1 * np.sin(2 * np.pi * (date - start_date).days / 7)
            monthly_pattern = 1 + 0.15 * np.sin(2 * np.pi * date.month / 12)
            
            # Apply factors
            quantity = int(quantity * trend_factor * weekly_pattern * monthly_pattern)
            quantity = max(1, quantity)
            
            revenue = price * quantity
            
            records.append({
                'date': date,
                'product_id': product['id'],
                'product_name': product['name'],
                'category': product['category'],
                'quantity': quantity,
                'price': round(price, 2),
                'revenue': round(revenue, 2)
            })
    
    df = pd.DataFrame(records)
    df = df.sort_values('date')
    
    # Create output directory if it doesn't exist
    os.makedirs(os.path.dirname(output_file) if os.path.dirname(output_file) else '.', exist_ok=True)
    
    # Save to CSV
    df.to_csv(output_file, index=False)
    print(f"\nSample data generated successfully!")
    print(f"  File: {output_file}")
    print(f"  Records: {len(df)}")
    print(f"  Date range: {df['date'].min()} to {df['date'].max()}")
    print(f"  Total revenue: ${df['revenue'].sum():,.2f}")
    print(f"  Average daily revenue: ${df.groupby('date')['revenue'].sum().mean():,.2f}")
    
    return df

if __name__ == "__main__":
    # Generate 1 year of data
    df = generate_sample_data(n_days=365, output_file="data/sample_sales.csv")
    
    # Also generate a smaller sample for quick testing
    df_sample = generate_sample_data(n_days=90, output_file="data/sample_sales_small.csv")

