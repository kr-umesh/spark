#!/bin/bash
# Unix/Linux/Mac script to run the JSON Data Cleaner application

echo "Starting JSON Data Cleaner Application..."

# Check if Python is installed
if ! command -v python3 &> /dev/null
then
    echo "Error: Python is not installed or not in PATH"
    echo "Please install Python 3.7 or higher and ensure it's in your PATH"
    exit 1
fi

# Check if pip is installed
if ! command -v pip3 &> /dev/null
then
    echo "Error: pip is not installed"
    echo "Please install pip to manage Python packages"
    exit 1
fi

# Install required packages
echo "Installing required Python packages..."
pip3 install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "Error: Failed to install required packages"
    exit 1
fi

# Check if Spark is installed
if ! command -v spark-submit &> /dev/null
then
    echo "Warning: Apache Spark is not installed or not in PATH"
    echo "The application will still run, but Spark processing will not work"
    echo "Please install Apache Spark and add spark-submit to your PATH"
    echo ""
fi

# Start the Flask application
echo "Starting the Flask backend server..."
echo "The application will be available at http://localhost:5000"
echo "Press Ctrl+C to stop the server"
python3 backend/app.py