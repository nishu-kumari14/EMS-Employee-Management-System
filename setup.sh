#!/bin/bash

echo "🛠️  Setting up Employee Management System"
echo "========================================="

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source .venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "✅ Setup completed successfully!"
echo ""
echo "🚀 To start the application, run:"
echo "   ./start.sh"
echo ""
echo "🌐 Or manually run:"
echo "   source .venv/bin/activate"
echo "   python app.py"
