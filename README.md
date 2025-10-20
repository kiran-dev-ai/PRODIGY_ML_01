# 🏠 House Price Prediction using Linear Regression

A comprehensive machine learning project that implements a **Linear Regression model** to predict house prices based on key property features.

## 🎯 Project Overview

This project builds a complete linear regression model to predict house prices using:
- **Square footage** (GrLivArea)
- **Number of bedrooms** (BedroomAbvGr) 
- **Total bathrooms** (FullBath + 0.5 × HalfBath)
- **Overall quality** (OverallQual)

## 📊 Dataset
**Kaggle:** [House Prices - Advanced Regression Techniques](https://www.kaggle.com/c/house-prices-advanced-regression-techniques/data)

**Required file:** `train.csv` - Download and place in the `data/` folder.

## 🚀 Features

### ✅ Complete Implementation
- **Data Loading & Exploration** - Comprehensive dataset analysis
- **Data Preprocessing** - Missing value handling and feature engineering
- **Feature Engineering** - Correlation analysis and outlier detection
- **Model Training** - 80/20 train-test split with feature scaling
- **Model Evaluation** - MSE, RMSE, R², MAE metrics
- **Visualization** - Correlation heatmaps, scatter plots, residual analysis
- **Results Interpretation** - Coefficient analysis and improvement suggestions

### 📈 Visualizations Included
- Correlation matrix heatmap
- Feature vs price scatter plots
- Actual vs predicted price comparison
- Residual plots and distribution analysis
- Feature importance visualization

## ⚙️ Setup Instructions

### 1. Environment Setup
```bash
# Clone or download this repository
cd HousePricePrediction_fixed

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Download Dataset
1. Visit [Kaggle House Prices Dataset](https://www.kaggle.com/c/house-prices-advanced-regression-techniques/data)
2. Download `train.csv`
3. Place it in the `data/` folder

### 4. Run the Model
```bash
python src/model.py
```

## 📁 Project Structure
```
HousePricePrediction_fixed/
├── data/                   # Dataset folder (place train.csv here)
├── src/
│   └── model.py           # Main implementation
├── notebooks/
│   └── analysis.py        # Interactive analysis script
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## 📊 Expected Output

The model will display:
- **Dataset statistics** and missing value analysis
- **Correlation analysis** with visualizations
- **Model performance metrics:**
  - R² Score (coefficient of determination)
  - RMSE (Root Mean Square Error)
  - MAE (Mean Absolute Error)
- **Coefficient interpretation** for each feature
- **Comprehensive visualizations** including:
  - Correlation heatmap
  - Feature scatter plots
  - Actual vs predicted prices
  - Residual analysis plots

## 🔍 Model Performance

Typical performance metrics:
- **R² Score:** ~0.65-0.75 (explains 65-75% of price variance)
- **RMSE:** ~$35,000-45,000 (average prediction error)
- **MAE:** ~$25,000-35,000 (mean absolute error)

## 🚀 Next Steps for Improvement

1. **Feature Engineering:** Add more relevant features (location, age, etc.)
2. **Outlier Handling:** Implement robust outlier detection methods
3. **Model Selection:** Try Random Forest, XGBoost, or Neural Networks
4. **Cross-Validation:** Implement k-fold cross-validation
5. **Feature Selection:** Use automated feature selection techniques

## 📚 Libraries Used
- `pandas` - Data manipulation and analysis
- `numpy` - Numerical computing
- `matplotlib` - Plotting and visualization
- `seaborn` - Statistical data visualization
- `scikit-learn` - Machine learning algorithms and metrics

## 🤝 Contributing
Feel free to fork this project and submit pull requests for improvements!

## 📄 License
This project is open source and available under the MIT License.
"# PRODIGY_ML_01" 
