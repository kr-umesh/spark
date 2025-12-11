@echo off
REM Windows batch script to run the JSON Data Cleaner application

echo Starting JSON Data Cleaner Application...

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.7 or higher and ensure it's in your PATH
    pause
    exit /b 1
)

REM Check if pip is installed
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: pip is not installed
    echo Please install pip to manage Python packages
    pause
    exit /b 1
)

REM Install required packages
echo Installing required Python packages...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Error: Failed to install required packages
    pause
    exit /b 1
)

REM Check if Spark is installed
spark-submit --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Warning: Apache Spark is not installed or not in PATH
    echo The application will still run, but Spark processing will not work
    echo Please install Apache Spark and add spark-submit to your PATH
    echo.
)

REM Start the Flask application
echo Starting the Flask backend server...
echo The application will be available at http://localhost:5000
echo Press Ctrl+C to stop the server
python backend/app.py

pause