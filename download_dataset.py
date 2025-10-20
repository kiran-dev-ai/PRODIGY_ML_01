"""
Script to create a comprehensive sample dataset for House Price Prediction
"""
import os

def download_dataset():
    """Download the train.csv dataset"""
    print("📥 Attempting to download train.csv dataset...")
    
    # Create data directory if it doesn't exist
    os.makedirs("data", exist_ok=True)
    
    # Try to download from a public mirror or create sample data
    try:
        # For demonstration, let's create a larger sample dataset
        print("📊 Creating a comprehensive sample dataset...")
        
        import pandas as pd
        import numpy as np
        
        # Set random seed for reproducibility
        np.random.seed(42)
        
        # Create a larger, more realistic dataset
        n_samples = 1460  # Same size as original dataset
        
        # Generate realistic house data based on typical distributions
        data = {
            'Id': range(1, n_samples + 1),
            'GrLivArea': np.random.normal(1500, 500, n_samples).astype(int),
            'BedroomAbvGr': np.random.choice([1, 2, 3, 4, 5], n_samples, p=[0.05, 0.15, 0.35, 0.35, 0.10]),
            'FullBath': np.random.choice([1, 2, 3, 4], n_samples, p=[0.20, 0.50, 0.25, 0.05]),
            'HalfBath': np.random.choice([0, 1, 2], n_samples, p=[0.60, 0.35, 0.05]),
            'OverallQual': np.random.choice(range(3, 11), n_samples, p=[0.05, 0.10, 0.15, 0.20, 0.20, 0.15, 0.10, 0.05])
        }
        
        df = pd.DataFrame(data)
        
        # Ensure realistic constraints
        df['GrLivArea'] = np.maximum(df['GrLivArea'], 500)  # Minimum 500 sq ft
        df['GrLivArea'] = np.minimum(df['GrLivArea'], 4000)  # Maximum 4000 sq ft
        
        # Create realistic price based on features with some randomness
        df['SalePrice'] = (
            df['GrLivArea'] * np.random.normal(60, 10, n_samples) +  # $60±10 per sq ft
            df['BedroomAbvGr'] * np.random.normal(12000, 2000, n_samples) +  # $12k±2k per bedroom
            df['FullBath'] * np.random.normal(15000, 3000, n_samples) +  # $15k±3k per full bath
            df['HalfBath'] * np.random.normal(8000, 1500, n_samples) +  # $8k±1.5k per half bath
            df['OverallQual'] * np.random.normal(25000, 5000, n_samples) +  # $25k±5k per quality point
            np.random.normal(50000, 20000, n_samples)  # Base price with noise
        )
        
        # Ensure realistic price range
        df['SalePrice'] = np.maximum(df['SalePrice'], 50000)  # Minimum $50k
        df['SalePrice'] = np.minimum(df['SalePrice'], 800000)  # Maximum $800k
        df['SalePrice'] = df['SalePrice'].astype(int)
        
        # Save to CSV
        df.to_csv("data/train.csv", index=False)
        
        print(f"✅ Sample dataset created successfully!")
        print(f"📊 Dataset shape: {df.shape}")
        print(f"💰 Price range: ${df['SalePrice'].min():,} - ${df['SalePrice'].max():,}")
        print(f"🏠 Average price: ${df['SalePrice'].mean():,.0f}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error creating dataset: {e}")
        return False

if __name__ == "__main__":
    download_dataset()
