@echo off
echo 🔧 Installing Python Libraries for House Price Prediction
echo ========================================================
echo.

echo 📦 Installing pandas...
py -m pip install pandas
if %errorlevel% neq 0 (
    echo ❌ Failed to install pandas with py, trying python...
    python -m pip install pandas
)

echo.
echo 📦 Installing numpy...
py -m pip install numpy
if %errorlevel% neq 0 (
    echo ❌ Failed to install numpy with py, trying python...
    python -m pip install numpy
)

echo.
echo 📦 Installing matplotlib...
py -m pip install matplotlib
if %errorlevel% neq 0 (
    echo ❌ Failed to install matplotlib with py, trying python...
    python -m pip install matplotlib
)

echo.
echo 📦 Installing seaborn...
py -m pip install seaborn
if %errorlevel% neq 0 (
    echo ❌ Failed to install seaborn with py, trying python...
    python -m pip install seaborn
)

echo.
echo 📦 Installing scikit-learn...
py -m pip install scikit-learn
if %errorlevel% neq 0 (
    echo ❌ Failed to install scikit-learn with py, trying python...
    python -m pip install scikit-learn
)

echo.
echo 🔍 Verifying installation...
py -c "import pandas, numpy, matplotlib, seaborn, sklearn; print('✅ All packages installed successfully!')"
if %errorlevel% neq 0 (
    echo ❌ Verification failed, trying with python...
    python -c "import pandas, numpy, matplotlib, seaborn, sklearn; print('✅ All packages installed successfully!')"
)

echo.
echo 🎯 Testing the model...
py src/model.py
if %errorlevel% neq 0 (
    echo ❌ Model test failed with py, trying python...
    python src/model.py
)

echo.
echo ✅ Installation complete! Yellow lines in VS Code should now be gone.
echo.
echo Press any key to exit...
pause >nul
