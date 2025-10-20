"""
🏠 House Price Prediction using Linear Regression
=================================================

This script implements a complete linear regression model to predict house prices
based on square footage, bedrooms, bathrooms, and overall quality.

Dataset: Kaggle House Prices - Advanced Regression Techniques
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

# Set style for better plots
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

def load_and_explore_data():
    """
    Step 1: Data Loading & Exploration
    """
    print("=" * 60)
    print("🏠 HOUSE PRICE PREDICTION - DATA LOADING & EXPLORATION")
    print("=" * 60)
    
    # Load dataset
    data_path = os.path.join("data", "train.csv")
    
    if not os.path.exists(data_path):
        print("❌ Dataset not found!")
        print("📥 Please download 'train.csv' from:")
        print("   https://www.kaggle.com/c/house-prices-advanced-regression-techniques/data")
        print("   and place it in the 'data/' folder.")
        return None
    
    # Read data
    df = pd.read_csv(data_path)
    
    print(f"📊 Dataset Shape: {df.shape}")
    print(f"📋 Columns: {df.shape[1]}")
    print(f"🏠 Houses: {df.shape[0]}")
    
    # Display basic information
    print("\n📈 Dataset Info:")
    print(df.info())
    
    # Check for missing values in relevant columns
    relevant_columns = ['GrLivArea', 'BedroomAbvGr', 'FullBath', 'HalfBath', 'OverallQual', 'SalePrice']
    print(f"\n🔍 Missing Values in Relevant Columns:")
    missing_values = df[relevant_columns].isnull().sum()
    print(missing_values)
    
    # Statistical summary
    print(f"\n📊 Statistical Summary of Numerical Features:")
    print(df[relevant_columns].describe())
    
    return df

def preprocess_data(df):
    """
    Step 2: Data Preprocessing
    """
    print("\n" + "=" * 60)
    print("🔧 DATA PREPROCESSING")
    print("=" * 60)
    
    # Select relevant features
    features = ['GrLivArea', 'BedroomAbvGr', 'FullBath', 'HalfBath', 'OverallQual']
    target = 'SalePrice'
    
    # Create a copy for preprocessing
    df_processed = df[features + [target]].copy()
    
    # Handle missing values
    print(f"🔍 Missing values before preprocessing:")
    print(df_processed.isnull().sum())
    
    # Fill missing values with median for numerical columns
    for col in features:
        if df_processed[col].isnull().sum() > 0:
            df_processed[col].fillna(df_processed[col].median(), inplace=True)
            print(f"✅ Filled missing values in {col} with median")
    
    # Create TotalBath feature
    df_processed['TotalBath'] = df_processed['FullBath'] + (0.5 * df_processed['HalfBath'])
    print(f"✅ Created TotalBath feature: FullBath + (0.5 * HalfBath)")
    
    # Final feature set
    final_features = ['GrLivArea', 'BedroomAbvGr', 'TotalBath', 'OverallQual']
    
    # Remove rows with missing target values
    df_processed = df_processed.dropna(subset=[target])
    
    print(f"\n📊 Final Dataset Shape: {df_processed.shape}")
    print(f"🎯 Features: {final_features}")
    print(f"💰 Target: {target}")
    
    return df_processed, final_features, target

def feature_engineering_and_visualization(df_processed, final_features, target):
    """
    Step 3: Feature Engineering & Visualization
    """
    print("\n" + "=" * 60)
    print("📊 FEATURE ENGINEERING & VISUALIZATION")
    print("=" * 60)
    
    # Create correlation matrix
    correlation_data = df_processed[final_features + [target]]
    correlation_matrix = correlation_data.corr()
    
    # Plot correlation heatmap
    plt.figure(figsize=(10, 8))
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0,
                square=True, linewidths=0.5, cbar_kws={"shrink": .8})
    plt.title('🏠 Correlation Matrix: Features vs Sale Price', fontsize=16, pad=20)
    plt.tight_layout()
    plt.show()
    
    # Plot scatter plots for each feature vs sale price
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    axes = axes.ravel()
    
    for i, feature in enumerate(final_features):
        axes[i].scatter(df_processed[feature], df_processed[target], alpha=0.6, s=20)
        axes[i].set_xlabel(feature)
        axes[i].set_ylabel('Sale Price ($)')
        axes[i].set_title(f'{feature} vs Sale Price')
        axes[i].grid(True, alpha=0.3)
        
        # Add correlation coefficient
        corr = df_processed[feature].corr(df_processed[target])
        axes[i].text(0.05, 0.95, f'Correlation: {corr:.3f}', 
                    transform=axes[i].transAxes, fontsize=10,
                    bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))
    
    plt.suptitle('🏠 Feature vs Sale Price Scatter Plots', fontsize=16)
    plt.tight_layout()
    plt.show()
    
    # Check for outliers using IQR method
    print(f"\n🔍 Outlier Detection (IQR Method):")
    for feature in final_features:
        Q1 = df_processed[feature].quantile(0.25)
        Q3 = df_processed[feature].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        
        outliers = df_processed[(df_processed[feature] < lower_bound) | 
                               (df_processed[feature] > upper_bound)]
        print(f"   {feature}: {len(outliers)} outliers ({len(outliers)/len(df_processed)*100:.1f}%)")

def train_model(df_processed, final_features, target):
    """
    Step 4: Model Training
    """
    print("\n" + "=" * 60)
    print("🤖 MODEL TRAINING")
    print("=" * 60)
    
    # Prepare data
    X = df_processed[final_features]
    y = df_processed[target]
    
    # Split data (80-20 split)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    print(f"📊 Training set size: {X_train.shape[0]} samples")
    print(f"📊 Test set size: {X_test.shape[0]} samples")
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    print("✅ Features scaled using StandardScaler")
    
    # Initialize and train Linear Regression model
    model = LinearRegression()
    model.fit(X_train_scaled, y_train)
    
    print("✅ Linear Regression model trained successfully")
    
    # Print model coefficients and intercept
    print(f"\n📈 Model Coefficients:")
    for i, feature in enumerate(final_features):
        print(f"   {feature}: {model.coef_[i]:.2f}")
    print(f"   Intercept: {model.intercept_:.2f}")
    
    return model, scaler, X_train_scaled, X_test_scaled, y_train, y_test

def evaluate_model(model, scaler, X_test_scaled, y_test, final_features):
    """
    Step 5: Model Evaluation
    """
    print("\n" + "=" * 60)
    print("📊 MODEL EVALUATION")
    print("=" * 60)
    
    # Make predictions
    y_pred = model.predict(X_test_scaled)
    
    # Calculate metrics
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, y_pred)
    mae = mean_absolute_error(y_test, y_pred)
    
    print(f"📈 Evaluation Metrics:")
    print(f"   Mean Squared Error (MSE): ${mse:,.2f}")
    print(f"   Root Mean Squared Error (RMSE): ${rmse:,.2f}")
    print(f"   Mean Absolute Error (MAE): ${mae:,.2f}")
    print(f"   R-squared Score: {r2:.4f} ({r2*100:.2f}%)")
    
    # Create visualizations
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))
    
    # 1. Actual vs Predicted scatter plot
    axes[0, 0].scatter(y_test, y_pred, alpha=0.6, s=20)
    axes[0, 0].plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)
    axes[0, 0].set_xlabel('Actual Price ($)')
    axes[0, 0].set_ylabel('Predicted Price ($)')
    axes[0, 0].set_title('Actual vs Predicted Prices')
    axes[0, 0].grid(True, alpha=0.3)
    
    # Add R² score to plot
    axes[0, 0].text(0.05, 0.95, f'R² = {r2:.4f}', transform=axes[0, 0].transAxes,
                   bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))
    
    # 2. Residual plot
    residuals = y_test - y_pred
    axes[0, 1].scatter(y_pred, residuals, alpha=0.6, s=20)
    axes[0, 1].axhline(y=0, color='r', linestyle='--')
    axes[0, 1].set_xlabel('Predicted Price ($)')
    axes[0, 1].set_ylabel('Residuals ($)')
    axes[0, 1].set_title('Residual Plot')
    axes[0, 1].grid(True, alpha=0.3)
    
    # 3. Distribution of residuals
    axes[1, 0].hist(residuals, bins=30, alpha=0.7, edgecolor='black')
    axes[1, 0].set_xlabel('Residuals ($)')
    axes[1, 0].set_ylabel('Frequency')
    axes[1, 0].set_title('Distribution of Residuals')
    axes[1, 0].grid(True, alpha=0.3)
    
    # 4. Feature importance (coefficients)
    feature_importance = np.abs(model.coef_)
    axes[1, 1].bar(final_features, feature_importance)
    axes[1, 1].set_xlabel('Features')
    axes[1, 1].set_ylabel('Absolute Coefficient Value')
    axes[1, 1].set_title('Feature Importance (Coefficients)')
    axes[1, 1].tick_params(axis='x', rotation=45)
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.suptitle('🏠 Model Evaluation Visualizations', fontsize=16)
    plt.tight_layout()
    plt.show()
    
    return y_pred, residuals, mse, rmse, r2, mae

def interpret_results(model, final_features, r2, rmse, mae):
    """
    Step 6: Results Interpretation
    """
    print("\n" + "=" * 60)
    print("🔍 RESULTS INTERPRETATION")
    print("=" * 60)
    
    print(f"📊 Model Performance Summary:")
    print(f"   • R² Score: {r2:.4f} - The model explains {r2*100:.2f}% of the variance in house prices")
    print(f"   • RMSE: ${rmse:,.2f} - Average prediction error")
    print(f"   • MAE: ${mae:,.2f} - Mean absolute prediction error")
    
    print(f"\n🎯 Coefficient Interpretation:")
    print(f"   Each coefficient represents the change in house price for a 1-unit increase")
    print(f"   in the standardized feature (after scaling):")
    
    for i, feature in enumerate(final_features):
        coef = model.coef_[i]
        print(f"   • {feature}: ${coef:,.2f}")
        if coef > 0:
            print(f"     → Positive impact: Higher {feature} increases price")
        else:
            print(f"     → Negative impact: Higher {feature} decreases price")
    
    print(f"\n💡 Model Performance Analysis:")
    if r2 > 0.7:
        print(f"   ✅ Good model performance! R² > 0.7 indicates strong predictive power")
    elif r2 > 0.5:
        print(f"   ⚠️  Moderate model performance. R² between 0.5-0.7 indicates room for improvement")
    else:
        print(f"   ❌ Poor model performance. R² < 0.5 indicates weak predictive power")
    
    print(f"\n🚀 Potential Improvements:")
    print(f"   • Feature Engineering: Add more relevant features (location, age, etc.)")
    print(f"   • Data Quality: Handle outliers more carefully")
    print(f"   • Model Selection: Try other algorithms (Random Forest, XGBoost)")
    print(f"   • Feature Selection: Use techniques to select most important features")
    print(f"   • Cross-validation: Implement k-fold cross-validation for better evaluation")

def main():
    """
    Main function to run the complete house price prediction pipeline
    """
    print("🏠 HOUSE PRICE PREDICTION USING LINEAR REGRESSION")
    print("=" * 60)
    
    # Step 1: Load and explore data
    df = load_and_explore_data()
    if df is None:
        return
    
    # Step 2: Preprocess data
    df_processed, final_features, target = preprocess_data(df)
    
    # Step 3: Feature engineering and visualization
    feature_engineering_and_visualization(df_processed, final_features, target)
    
    # Step 4: Train model
    model, scaler, X_train_scaled, X_test_scaled, y_train, y_test = train_model(
        df_processed, final_features, target
    )
    
    # Step 5: Evaluate model
    y_pred, residuals, mse, rmse, r2, mae = evaluate_model(
        model, scaler, X_test_scaled, y_test, final_features
    )
    
    # Step 6: Interpret results
    interpret_results(model, final_features, r2, rmse, mae)
    
    print("\n" + "=" * 60)
    print("✅ HOUSE PRICE PREDICTION COMPLETED SUCCESSFULLY!")
    print("=" * 60)

if __name__ == "__main__":
    main()