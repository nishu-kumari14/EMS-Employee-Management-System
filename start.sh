#!/bin/bash

echo "🚀 Starting Employee Management System"
echo "======================================"

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "❌ Virtual environment not found. Please run setup first."
    exit 1
fi

# Activate virtual environment and start Flask
echo "📦 Activating virtual environment..."
source .venv/bin/activate

echo "🌟 Starting Flask application..."
echo "📍 Application will be available at: http://127.0.0.1:5000"
echo "🛑 Press Ctrl+C to stop the server"
echo ""

python app.py
