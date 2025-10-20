"""
🏠 House Price Prediction - Test Script
=======================================

This script tests the model with sample data to verify functionality.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import os
import warnings
warnings.filterwarnings('ignore')

def test_model():
    """Test the model with sample data"""
    print("🏠 Testing House Price Prediction Model")
    print("=" * 50)
    
    # Create sample data
    np.random.seed(42)
    n_samples = 1000
    
    # Generate realistic house data
    data = {
        'GrLivArea': np.random.normal(1500, 500, n_samples),
        'BedroomAbvGr': np.random.randint(1, 6, n_samples),
        'FullBath': np.random.randint(1, 4, n_samples),
        'HalfBath': np.random.randint(0, 3, n_samples),
        'OverallQual': np.random.randint(3, 10, n_samples)
    }
    
    df = pd.DataFrame(data)
    
    # Create realistic price based on features
    df['SalePrice'] = (
        df['GrLivArea'] * 50 +  # $50 per sq ft
        df['BedroomAbvGr'] * 10000 +  # $10k per bedroom
        df['FullBath'] * 15000 +  # $15k per full bath
        df['HalfBath'] * 7500 +  # $7.5k per half bath
        df['OverallQual'] * 20000 +  # $20k per quality point
        np.random.normal(0, 30000, n_samples)  # Random noise
    )
    
    # Ensure positive prices
    df['SalePrice'] = np.maximum(df['SalePrice'], 50000)
    
    print(f"📊 Sample dataset created: {df.shape}")
    print(f"💰 Price range: ${df['SalePrice'].min():,.0f} - ${df['SalePrice'].max():,.0f}")
    
    # Preprocess data
    df['TotalBath'] = df['FullBath'] + (0.5 * df['HalfBath'])
    final_features = ['GrLivArea', 'BedroomAbvGr', 'TotalBath', 'OverallQual']
    
    # Prepare data
    X = df[final_features]
    y = df['SalePrice']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train model
    model = LinearRegression()
    model.fit(X_train_scaled, y_train)
    
    # Make predictions
    y_pred = model.predict(X_test_scaled)
    
    # Calculate metrics
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, y_pred)
    mae = mean_absolute_error(y_test, y_pred)
    
    print(f"\n📊 Model Performance:")
    print(f"   R² Score: {r2:.4f}")
    print(f"   RMSE: ${rmse:,.2f}")
    print(f"   MAE: ${mae:,.2f}")
    
    print(f"\n🎯 Model Coefficients:")
    for i, feature in enumerate(final_features):
        print(f"   {feature}: {model.coef_[i]:.2f}")
    
    print(f"\n✅ Model test completed successfully!")
    print(f"   The model explains {r2*100:.1f}% of the variance in house prices")
    
    return True

if __name__ == "__main__":
    test_model()
