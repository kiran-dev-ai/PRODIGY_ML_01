@echo off
echo 🏠 House Price Prediction Project
echo ================================
echo.
echo Choose an option:
echo 1. Run Complete Project (Recommended)
echo 2. Run Full Featured Model (With Visualizations)
echo 3. Run Test Model
echo 4. Run Demo Output
echo 5. Install Required Packages
echo.
set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" (
    echo.
    echo 🚀 Running Complete Project...
    python run_project.py
) else if "%choice%"=="2" (
    echo.
    echo 🚀 Running Full Featured Model...
    python src/model.py
) else if "%choice%"=="3" (
    echo.
    echo 🚀 Running Test Model...
    python test_model.py
) else if "%choice%"=="4" (
    echo.
    echo 🚀 Running Demo Output...
    python demo_output.py
) else if "%choice%"=="5" (
    echo.
    echo 📦 Installing Required Packages...
    pip install pandas numpy matplotlib seaborn scikit-learn
    echo.
    echo ✅ Packages installed successfully!
) else (
    echo.
    echo ❌ Invalid choice. Please run the script again.
)

echo.
echo Press any key to exit...
pause >nul
