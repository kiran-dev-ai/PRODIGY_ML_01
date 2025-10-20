# 🏠 House Price Prediction - VS Code Setup Guide

## 🚀 Quick Start Instructions

### **Step 1: Open Project in VS Code**
1. Open VS Code
2. Click `File` → `Open Folder`
3. Navigate to: `C:\Users\Keerthan\Downloads\HousePricePrediction_fixed`
4. Click `Select Folder`

### **Step 2: Install Required Packages**
Open VS Code Terminal (`Ctrl + `` `) and run:

```bash
# Install all required packages
pip install pandas numpy matplotlib seaborn scikit-learn

# Or install from requirements.txt
pip install -r requirements.txt
```

### **Step 3: Run the Project**

#### **Option A: Run Complete Project (Recommended)**
```bash
python run_project.py
```

#### **Option B: Run Full Featured Version (With Visualizations)**
```bash
python src/model.py
```

#### **Option C: Run Test Version**
```bash
python test_model.py
```

## 📁 Project Structure in VS Code

```
HousePricePrediction_fixed/
├── 📁 data/
│   └── train.csv              # Dataset file
├── 📁 src/
│   └── model.py               # Main implementation
├── 📁 notebooks/
│   └── analysis.py            # Interactive analysis
├── run_project.py             # Complete project runner
├── test_model.py              # Test version
├── demo_output.py             # Demo output
├── requirements.txt           # Dependencies
└── README.md                  # Documentation
```

## ⚙️ VS Code Configuration

### **Python Interpreter Setup**
1. Press `Ctrl + Shift + P`
2. Type: `Python: Select Interpreter`
3. Choose your Python installation
4. Verify in bottom-left corner of VS Code

### **Recommended VS Code Extensions**
Install these extensions for better experience:
- **Python** (by Microsoft)
- **Jupyter** (by Microsoft)
- **Python Docstring Generator**
- **Python Indent**

## 🎯 Running Different Versions

### **1. Complete Analysis (No External Dependencies)**
```bash
python run_project.py
```
**Output:** Full analysis with all metrics and insights

### **2. Full Featured Version (With Charts)**
```bash
python src/model.py
```
**Output:** Complete analysis + matplotlib/seaborn visualizations

### **3. Quick Test**
```bash
python test_model.py
```
**Output:** Basic model testing with sample data

### **4. Demo Output**
```bash
python demo_output.py
```
**Output:** Sample output demonstration

## 🔧 Troubleshooting

### **If packages are not found:**
```bash
# Try installing with --user flag
python -m pip install --user pandas numpy matplotlib seaborn scikit-learn

# Or use py launcher
py -m pip install pandas numpy matplotlib seaborn scikit-learn
```

### **If Python is not recognized:**
1. Check Python installation: `python --version`
2. Add Python to PATH environment variable
3. Restart VS Code after PATH changes

### **If virtual environment issues:**
```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Install packages
pip install -r requirements.txt
```

## 📊 Expected Output

When you run the project, you'll see:

```
🏠 HOUSE PRICE PREDICTION USING LINEAR REGRESSION
============================================================

📊 Dataset Shape: (100, 7)
📋 Columns: 7
🏠 Houses: 100

📈 Dataset Info:
Columns: Id, GrLivArea, BedroomAbvGr, FullBath, HalfBath, OverallQual, SalePrice

🔍 Missing Values in Relevant Columns:
GrLivArea       0
BedroomAbvGr    0
FullBath        0
HalfBath        0
OverallQual     0
SalePrice       0

📊 Statistical Summary of Numerical Features:
GrLivArea: min=850, max=3000, mean=1762
BedroomAbvGr: min=2, max=4, mean=3.1
FullBath: min=1, max=2, mean=1.6
HalfBath: min=0, max=1, mean=0.5
OverallQual: min=4, max=8, mean=6.6
SalePrice: min=$85,000, max=$400,000, mean=$207,304

... [Complete analysis continues]
```

## 🎯 Key Features You'll See

✅ **Data Loading & Exploration**
✅ **Data Preprocessing** 
✅ **Feature Engineering**
✅ **Model Training**
✅ **Model Evaluation**
✅ **Results Interpretation**
✅ **Performance Metrics**
✅ **Visualizations** (if using src/model.py)

## 🚀 Next Steps

1. **Run the project** using any of the methods above
2. **Analyze the results** and understand the metrics
3. **Experiment** with different features or parameters
4. **Visualize** the data using the full featured version

## 💡 Pro Tips for VS Code

- Use `Ctrl + Shift + P` for command palette
- Use `Ctrl + `` ` to open terminal
- Use `F5` to debug Python files
- Use `Ctrl + F5` to run without debugging
- Use `Ctrl + Shift + E` to focus on Explorer

Happy coding! 🏠✨
