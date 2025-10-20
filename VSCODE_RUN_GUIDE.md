# 🏠 House Price Prediction - VS Code Running Guide

## 🚀 **EASIEST WAY TO RUN IN VS CODE**

### **Method 1: Using VS Code Debugger (Recommended)**

1. **Open VS Code** and navigate to your project folder
2. **Press `F5`** or go to `Run` → `Start Debugging`
3. **Select configuration:**
   - `🏠 Run Complete Project` (Recommended)
   - `📊 Run Full Featured Model` (With charts)
   - `🧪 Run Test Model` (Quick test)
   - `📋 Run Demo Output` (Demo only)

### **Method 2: Using Terminal**

1. **Open Terminal** in VS Code (`Ctrl + `` `)
2. **Run one of these commands:**

```bash
# Complete project (works immediately)
python run_project.py

# Full featured version (needs packages)
python src/model.py

# Test version
python test_model.py

# Demo output
python demo_output.py
```

### **Method 3: Using Batch File**

1. **Double-click** `run_project.bat` in Windows Explorer
2. **Choose option** from the menu (1-5)
3. **Press Enter** to run

## 📋 **Step-by-Step VS Code Setup**

### **Step 1: Open Project**
```
File → Open Folder → Select HousePricePrediction_fixed folder
```

### **Step 2: Install Packages (if needed)**
Open Terminal (`Ctrl + `` `) and run:
```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

### **Step 3: Run Project**
Choose any method above!

## 🎯 **VS Code Features You Can Use**

### **Debugging**
- **Set breakpoints** by clicking left margin
- **Press F5** to start debugging
- **Use F10** to step over
- **Use F11** to step into

### **Terminal Commands**
```bash
# Check Python version
python --version

# Check installed packages
pip list

# Install specific package
pip install pandas

# Run with specific Python
py src/model.py
```

### **File Explorer**
- **Right-click** on any `.py` file
- **Select** "Run Python File in Terminal"
- **Or** press `Ctrl + F5`

## 🔧 **Troubleshooting in VS Code**

### **Python Not Found**
1. Press `Ctrl + Shift + P`
2. Type: `Python: Select Interpreter`
3. Choose your Python installation

### **Packages Not Found**
```bash
# Try different installation methods
python -m pip install pandas
py -m pip install pandas
pip install --user pandas
```

### **Terminal Issues**
1. Go to `Terminal` → `New Terminal`
2. Or press `Ctrl + Shift + `` `

## 📊 **What You'll See When Running**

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

## 🎯 **Quick Commands for VS Code**

| Action | Shortcut | Description |
|--------|----------|-------------|
| Open Terminal | `Ctrl + `` ` | Open integrated terminal |
| Run File | `Ctrl + F5` | Run current Python file |
| Debug | `F5` | Start debugging |
| Command Palette | `Ctrl + Shift + P` | Access all commands |
| File Explorer | `Ctrl + Shift + E` | Focus on file explorer |
| Search | `Ctrl + Shift + F` | Search in files |

## 🚀 **Pro Tips**

1. **Use the Debugger**: Set breakpoints and step through code
2. **Multiple Terminals**: Open multiple terminals for different tasks
3. **Integrated Git**: Use VS Code's built-in Git features
4. **Extensions**: Install Python extensions for better experience
5. **Snippets**: Use code snippets for faster coding

## ✅ **Ready to Run!**

Your project is now fully configured for VS Code. Just:

1. **Open the project** in VS Code
2. **Press F5** or use terminal
3. **Choose your preferred method**
4. **Enjoy the analysis!** 🏠✨

---

**Need help?** Check the `VSCODE_SETUP.md` file for detailed instructions!
