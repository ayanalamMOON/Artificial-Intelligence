#!/bin/bash
# Setup script for OneNote to PDF Converter (Linux/Mac/Git Bash)
# This script ensures all dependencies are installed in the virtual environment

set -e  # Exit on error

echo "========================================"
echo "OneNote to PDF Converter - Setup"
echo "========================================"
echo

# Check if we're in the right directory
if [ ! -f "requirements.txt" ]; then
    echo "ERROR: requirements.txt not found!"
    echo "Please run this script from the one_to_pdf directory"
    exit 1
fi

# Check Python installation
if ! command -v python &> /dev/null && ! command -v python3 &> /dev/null; then
    echo "ERROR: Python is not installed or not in PATH"
    exit 1
fi

# Use python3 if available, otherwise python
PYTHON_CMD="python"
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
fi

echo "[1/5] Checking Python version..."
$PYTHON_CMD --version

# Navigate to parent directory
cd ..

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo
    echo "[2/5] Creating virtual environment..."
    $PYTHON_CMD -m venv .venv
else
    echo
    echo "[2/5] Virtual environment already exists"
fi

# Activate virtual environment
echo
echo "[3/5] Activating virtual environment..."
source .venv/bin/activate || source .venv/Scripts/activate

# Upgrade pip
echo
echo "[4/5] Upgrading pip..."
python -m pip install --upgrade pip

# Install dependencies
echo
echo "[5/5] Installing Python dependencies from requirements.txt..."
cd one_to_pdf
pip install -r requirements.txt

# Check for Node.js
echo
echo "[6/7] Checking Node.js installation..."
if ! command -v node &> /dev/null; then
    echo "WARNING: Node.js is not installed"
    echo "Please install Node.js from https://nodejs.org"
    echo "Then run: npm install"
else
    node --version
    echo
    echo "[7/7] Installing Node.js dependencies..."
    npm install
fi

echo
echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo
echo "Virtual environment is activated at: $(pwd)/../.venv"
echo
echo "Next steps:"
echo "1. Configure your Azure credentials in config.json"
echo "2. Run the GUI: python gui_converter.py"
echo "3. Or use CLI: python converter.py --help"
echo
echo "To activate the virtual environment later:"
echo "  source ../.venv/bin/activate"
echo "  # or on Git Bash/Windows:"
echo "  source ../.venv/Scripts/activate"
echo
