# 🔧 VS Code Package Import Prompt - Complete Solution

## 🎯 **PROMPT TO IMPORT ALL PACKAGES IN VS CODE**

### **Step 1: Open VS Code Terminal**
- Press `Ctrl + `` ` (backtick) to open terminal
- OR go to `Terminal` → `New Terminal`

### **Step 2: Run This Command**
Copy and paste this command in the terminal:

```bash
py -m pip install pandas numpy matplotlib seaborn scikit-learn
```

### **Step 3: Alternative Commands (if first doesn't work)**
Try these one by one:

```bash
# Method 1: Using py launcher
py -m pip install pandas numpy matplotlib seaborn scikit-learn

# Method 2: Using python -m pip
python -m pip install pandas numpy matplotlib seaborn scikit-learn

# Method 3: Using pip directly
pip install pandas numpy matplotlib seaborn scikit-learn

# Method 4: Install with --user flag
python -m pip install --user pandas numpy matplotlib seaborn scikit-learn
```

### **Step 4: Verify Installation**
Run this command to check if all packages are installed:

```bash
py -c "import pandas, numpy, matplotlib, seaborn, sklearn; print('✅ All packages imported successfully!')"
```

### **Step 5: Reload VS Code Window**
- Press `Ctrl + Shift + P`
- Type: `Developer: Reload Window`
- Press Enter

## 🚀 **AUTOMATED SOLUTION**

### **Option 1: Use the Batch File**
1. **Double-click `install_packages.bat`** in Windows Explorer
2. **Wait for installation to complete**
3. **Reload VS Code window**

### **Option 2: VS Code Tasks**
1. **Press `Ctrl + Shift + P`**
2. **Type: `Tasks: Run Task`**
3. **Select: `Install Python Packages`**

## 📋 **REQUIRED PACKAGES FOR model.py**

Your `model.py` needs these packages:

```python
import pandas as pd          # Data manipulation and analysis
import numpy as np           # Numerical computing
import matplotlib.pyplot as plt  # Plotting and visualization
import seaborn as sns        # Statistical data visualization
from sklearn.model_selection import train_test_split  # Data splitting
from sklearn.linear_model import LinearRegression     # Linear regression model
from sklearn.preprocessing import StandardScaler      # Feature scaling
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error  # Model evaluation
import os                   # Operating system interface
import warnings             # Warning control
```

## 🔧 **VS CODE SPECIFIC FIXES**

### **Fix 1: Select Correct Python Interpreter**
1. **Press `Ctrl + Shift + P`**
2. **Type: `Python: Select Interpreter`**
3. **Choose the Python installation that has packages**

### **Fix 2: Update VS Code Settings**
Add this to your VS Code settings.json:

```json
{
    "python.defaultInterpreterPath": "python",
    "python.terminal.activateEnvironment": true,
    "python.analysis.autoImportCompletions": true,
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": false
}
```

### **Fix 3: Install Python Extension**
1. **Press `Ctrl + Shift + X`** (Extensions)
2. **Search for: `Python`**
3. **Install the Microsoft Python extension**

## 🎯 **QUICK COMMANDS TO COPY-PASTE**

### **Command 1: Install All Packages**
```bash
py -m pip install pandas numpy matplotlib seaborn scikit-learn
```

### **Command 2: Verify Installation**
```bash
py -c "import pandas, numpy, matplotlib, seaborn, sklearn; print('✅ All packages work!')"
```

### **Command 3: Test Model**
```bash
py src/model.py
```

## 🔍 **TROUBLESHOOTING**

### **If packages still show yellow lines:**

1. **Check Python version:**
   ```bash
   py --version
   python --version
   ```

2. **Check pip version:**
   ```bash
   py -m pip --version
   ```

3. **Check what's installed:**
   ```bash
   py -m pip list
   ```

4. **Reinstall packages:**
   ```bash
   py -m pip uninstall pandas numpy matplotlib seaborn scikit-learn
   py -m pip install pandas numpy matplotlib seaborn scikit-learn
   ```

## ✅ **SUCCESS INDICATORS**

You'll know it's working when:
- ✅ **No yellow lines** under import statements in `model.py`
- ✅ **VS Code autocomplete** shows package names
- ✅ **Terminal shows** "All packages imported successfully!"
- ✅ **Model runs** without import errors

## 🚀 **RECOMMENDED WORKFLOW**

1. **Open VS Code Terminal** (`Ctrl + `` `)
2. **Run:** `py -m pip install pandas numpy matplotlib seaborn scikit-learn`
3. **Wait for installation**
4. **Run:** `py -c "import pandas, numpy, matplotlib, seaborn, sklearn; print('✅ Success!')"`
5. **Reload VS Code window** (`Ctrl + Shift + P` → "Developer: Reload Window")
6. **Check `model.py`** - yellow lines should be gone!

## 🎯 **ALTERNATIVE: Use Working Version**

If packages continue to cause issues, use the version that works without external dependencies:

```bash
py run_project.py
```

This gives you the complete analysis without any import issues!

---

**Copy and paste the commands above to fix the yellow lines in your `model.py` file!** 🏠✨
