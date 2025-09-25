#!/bin/bash

# E-Tongue System Startup Script

echo "Starting E-Tongue Water Analysis System..."
echo "========================================"

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python3 is not installed. Please install Python3 first."
    exit 1
fi

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "Error: pip3 is not installed. Please install pip3 first."
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Check if Flask app exists
if [ ! -f "app.py" ]; then
    echo "Error: app.py not found. Please ensure you're in the correct directory."
    exit 1
fi

# Get local IP address
LOCAL_IP=$(ifconfig | grep "inet " | grep -v 127.0.0.1 | awk '{print $2}' | head -1)
echo "Local IP address: $LOCAL_IP"
echo "Flask server will be available at: http://$LOCAL_IP:5000"
echo ""

# Start Flask application
echo "Starting Flask application..."
echo "Press Ctrl+C to stop the server"
echo ""

python app.py
