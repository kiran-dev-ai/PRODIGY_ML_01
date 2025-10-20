"""
🏠 House Price Prediction - Jupyter Notebook Analysis
====================================================

This notebook provides an interactive analysis of the house price prediction model.
Run this in Jupyter Lab/Notebook for interactive exploration.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import warnings
warnings.filterwarnings('ignore')

# Set style
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

print("🏠 House Price Prediction - Interactive Analysis")
print("=" * 50)

# Load data
df = pd.read_csv("../data/train.csv")
print(f"Dataset loaded: {df.shape}")

# Quick overview
print("\n📊 Dataset Overview:")
print(df.head())

# Feature selection and preprocessing
features = ['GrLivArea', 'BedroomAbvGr', 'FullBath', 'HalfBath', 'OverallQual']
target = 'SalePrice'

df_processed = df[features + [target]].copy()
df_processed['TotalBath'] = df_processed['FullBath'] + (0.5 * df_processed['HalfBath'])

final_features = ['GrLivArea', 'BedroomAbvGr', 'TotalBath', 'OverallQual']
df_processed = df_processed[final_features + [target]].dropna()

print(f"\n✅ Processed dataset: {df_processed.shape}")
print(f"🎯 Features: {final_features}")

# Correlation analysis
correlation_matrix = df_processed.corr()
print(f"\n📈 Correlation with Sale Price:")
print(correlation_matrix['SalePrice'].sort_values(ascending=False))

# Model training
X = df_processed[final_features]
y = df_processed[target]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = LinearRegression()
model.fit(X_train_scaled, y_train)

# Predictions and evaluation
y_pred = model.predict(X_test_scaled)

mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)

print(f"\n📊 Model Performance:")
print(f"R² Score: {r2:.4f}")
print(f"RMSE: ${rmse:,.2f}")
print(f"MAE: ${mae:,.2f}")

print(f"\n🎯 Model Coefficients:")
for i, feature in enumerate(final_features):
    print(f"{feature}: {model.coef_[i]:.2f}")

print("\n✅ Analysis complete! Check the visualizations below.")