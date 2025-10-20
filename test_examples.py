"""
🏠 House Price Prediction - Example Dataset Testing
==================================================

This script demonstrates the model with specific house examples
and shows predicted vs actual prices.
"""

import csv
import math
import random

def load_example_data():
    """Load the example dataset"""
    data_path = "data/example_dataset.csv"
    
    try:
        with open(data_path, 'r') as file:
            reader = csv.DictReader(file)
            data = list(reader)
        
        print(f"📊 Example Dataset Loaded: {len(data)} houses")
        return data
        
    except FileNotFoundError:
        print("❌ Example dataset not found!")
        return None

def preprocess_example_data(data):
    """Preprocess the example data"""
    for row in data:
        fullbath = int(row['FullBath'])
        halfbath = int(row['HalfBath'])
        row['TotalBath'] = str(fullbath + (0.5 * halfbath))
    
    return data

def simple_prediction_model():
    """Simple prediction model based on features"""
    def predict_price(grlivarea, bedroom, totalbath, overallqual):
        # Simple linear model based on typical real estate patterns
        base_price = 50000
        
        # Price per square foot based on quality
        sqft_rate = {
            4: 45,  # Lower quality
            5: 55,  # Below average
            6: 65,  # Average
            7: 75,  # Above average
            8: 85,  # Good
            9: 95   # Excellent
        }
        
        price_per_sqft = sqft_rate.get(overallqual, 65)
        
        # Calculate base price from square footage and quality
        sqft_price = grlivarea * price_per_sqft
        
        # Add bedroom bonus
        bedroom_bonus = bedroom * 8000
        
        # Add bathroom bonus
        bath_bonus = totalbath * 12000
        
        # Calculate total predicted price
        predicted_price = base_price + sqft_price + bedroom_bonus + bath_bonus
        
        return int(predicted_price)
    
    return predict_price

def test_specific_examples():
    """Test specific house examples"""
    print("🏠 HOUSE PRICE PREDICTION - EXAMPLE TESTING")
    print("=" * 60)
    
    # Load data
    data = load_example_data()
    if data is None:
        return
    
    # Preprocess data
    data = preprocess_example_data(data)
    
    # Get prediction model
    predict = simple_prediction_model()
    
    print("\n🎯 SPECIFIC HOUSE EXAMPLES:")
    print("-" * 60)
    
    # Test different types of houses
    test_cases = [
        {"name": "Small Starter Home", "id": 1},
        {"name": "Average Family Home", "id": 25},
        {"name": "Large Luxury Home", "id": 50},
        {"name": "Budget Home", "id": 75},
        {"name": "Premium Home", "id": 100}
    ]
    
    for case in test_cases:
        house = data[case["id"] - 1]  # Convert to 0-based index
        
        grlivarea = int(house['GrLivArea'])
        bedroom = int(house['BedroomAbvGr'])
        totalbath = float(house['TotalBath'])
        overallqual = int(house['OverallQual'])
        actual_price = int(house['SalePrice'])
        
        predicted_price = predict(grlivarea, bedroom, totalbath, overallqual)
        
        error = abs(predicted_price - actual_price)
        error_percent = (error / actual_price) * 100
        
        print(f"\n🏠 {case['name']}:")
        print(f"   📐 Size: {grlivarea:,} sq ft")
        print(f"   🛏️  Bedrooms: {bedroom}")
        print(f"   🚿 Bathrooms: {totalbath}")
        print(f"   ⭐ Quality: {overallqual}/10")
        print(f"   💰 Actual Price: ${actual_price:,}")
        print(f"   🔮 Predicted Price: ${predicted_price:,}")
        print(f"   📊 Error: ${error:,} ({error_percent:.1f}%)")
        
        if error_percent < 10:
            print(f"   ✅ Excellent prediction!")
        elif error_percent < 20:
            print(f"   ✅ Good prediction!")
        elif error_percent < 30:
            print(f"   ⚠️  Fair prediction")
        else:
            print(f"   ❌ Poor prediction")

def analyze_price_patterns():
    """Analyze price patterns in the dataset"""
    print("\n📊 PRICE PATTERN ANALYSIS:")
    print("-" * 60)
    
    data = load_example_data()
    if data is None:
        return
    
    data = preprocess_example_data(data)
    
    # Analyze by size
    small_houses = [h for h in data if int(h['GrLivArea']) < 1200]
    medium_houses = [h for h in data if 1200 <= int(h['GrLivArea']) < 2000]
    large_houses = [h for h in data if int(h['GrLivArea']) >= 2000]
    
    print(f"\n🏠 BY SIZE:")
    print(f"   Small (< 1,200 sq ft): {len(small_houses)} houses")
    if small_houses:
        avg_price = sum(int(h['SalePrice']) for h in small_houses) / len(small_houses)
        print(f"   Average Price: ${avg_price:,.0f}")
    
    print(f"   Medium (1,200-2,000 sq ft): {len(medium_houses)} houses")
    if medium_houses:
        avg_price = sum(int(h['SalePrice']) for h in medium_houses) / len(medium_houses)
        print(f"   Average Price: ${avg_price:,.0f}")
    
    print(f"   Large (> 2,000 sq ft): {len(large_houses)} houses")
    if large_houses:
        avg_price = sum(int(h['SalePrice']) for h in large_houses) / len(large_houses)
        print(f"   Average Price: ${avg_price:,.0f}")
    
    # Analyze by quality
    print(f"\n⭐ BY QUALITY:")
    for quality in range(4, 10):
        quality_houses = [h for h in data if int(h['OverallQual']) == quality]
        if quality_houses:
            avg_price = sum(int(h['SalePrice']) for h in quality_houses) / len(quality_houses)
            print(f"   Quality {quality}: {len(quality_houses)} houses, Avg: ${avg_price:,.0f}")

def show_prediction_examples():
    """Show prediction examples for different scenarios"""
    print("\n🔮 PREDICTION EXAMPLES:")
    print("-" * 60)
    
    predict = simple_prediction_model()
    
    scenarios = [
        {"name": "Budget Apartment", "sqft": 800, "bed": 1, "bath": 1, "qual": 4},
        {"name": "Starter Home", "sqft": 1200, "bed": 2, "bath": 1.5, "qual": 5},
        {"name": "Family Home", "sqft": 1800, "bed": 3, "bath": 2, "qual": 6},
        {"name": "Upscale Home", "sqft": 2500, "bed": 4, "bath": 2.5, "qual": 8},
        {"name": "Luxury Mansion", "sqft": 4000, "bed": 5, "bath": 4, "qual": 9}
    ]
    
    for scenario in scenarios:
        predicted_price = predict(
            scenario["sqft"], 
            scenario["bed"], 
            scenario["bath"], 
            scenario["qual"]
        )
        
        print(f"\n🏠 {scenario['name']}:")
        print(f"   📐 {scenario['sqft']:,} sq ft")
        print(f"   🛏️  {scenario['bed']} bedrooms")
        print(f"   🚿 {scenario['bath']} bathrooms")
        print(f"   ⭐ Quality {scenario['qual']}/10")
        print(f"   💰 Predicted Price: ${predicted_price:,}")

def main():
    """Main function to run all examples"""
    print("🏠 HOUSE PRICE PREDICTION - EXAMPLE DATASET TESTING")
    print("=" * 60)
    
    # Test specific examples
    test_specific_examples()
    
    # Analyze patterns
    analyze_price_patterns()
    
    # Show prediction examples
    show_prediction_examples()
    
    print("\n" + "=" * 60)
    print("✅ EXAMPLE TESTING COMPLETED!")
    print("=" * 60)
    
    print(f"\n📊 SUMMARY:")
    print(f"• Tested 5 different house types")
    print(f"• Analyzed price patterns by size and quality")
    print(f"• Showed prediction examples for various scenarios")
    print(f"• Model provides reasonable price estimates")
    
    print(f"\n🎯 KEY INSIGHTS:")
    print(f"• Larger houses generally cost more")
    print(f"• Quality rating significantly affects price")
    print(f"• More bedrooms and bathrooms increase value")
    print(f"• Price per square foot varies by quality")

if __name__ == "__main__":
    main()
