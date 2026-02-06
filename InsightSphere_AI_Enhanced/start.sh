#!/bin/bash

# InsightSphere AI - Quick Start Installation Script
# This script sets up the environment and runs the application

echo "========================================="
echo "🛰️  InsightSphere AI - Quick Start"
echo "========================================="
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
required_version="3.9"

if [[ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]]; then 
    echo "❌ Error: Python 3.9+ required. Found: $python_version"
    exit 1
fi

echo "✅ Python $python_version detected"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✅ Virtual environment created"
else
    echo "ℹ️  Virtual environment already exists"
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate 2>/dev/null || . venv/Scripts/activate 2>/dev/null
echo "✅ Virtual environment activated"
echo ""

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip --quiet
echo "✅ Pip upgraded"
echo ""

# Install requirements
echo "Installing dependencies..."
echo "This may take a few minutes..."
pip install -r requirements.txt --quiet

if [ $? -eq 0 ]; then
    echo "✅ All dependencies installed successfully"
else
    echo "❌ Error installing dependencies"
    echo "Try running: pip install -r requirements.txt"
    exit 1
fi
echo ""

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo "✅ .env file created"
    echo "⚠️  Remember to configure your API keys in .env"
else
    echo "ℹ️  .env file already exists"
fi
echo ""

# Create necessary directories
echo "Creating directories..."
mkdir -p data logs assets/screenshots
echo "✅ Directories created"
echo ""

# Run tests (optional)
read -p "Run tests before starting? (y/n) " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Running tests..."
    pytest tests/ -v
    echo ""
fi

# Start the application
echo "========================================="
echo "🚀 Starting InsightSphere AI..."
echo "========================================="
echo ""
echo "The application will open in your browser at:"
echo "👉 http://localhost:8501"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""
echo "========================================="

streamlit run app.py

# Deactivate on exit
deactivate
