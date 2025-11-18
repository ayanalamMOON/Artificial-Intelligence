#!/bin/bash
# Quick fix installer - Run this if you get pip errors

echo "OneNote to PDF Converter - Quick Install Fix"
echo "=============================================="
echo

# Make sure we're in the right place
cd "$(dirname "$0")"

# Check if virtual environment exists
if [ ! -d "../.venv" ]; then
    echo "ERROR: Virtual environment not found at ../.venv"
    echo "Please run setup.sh first or create it manually:"
    echo "  cd .."
    echo "  python -m venv .venv"
    exit 1
fi

# Activate virtual environment
echo "Activating virtual environment..."
if [ -f "../.venv/Scripts/activate" ]; then
    source ../.venv/Scripts/activate
elif [ -f "../.venv/bin/activate" ]; then
    source ../.venv/bin/activate
else
    echo "ERROR: Could not find activation script"
    exit 1
fi

echo "Virtual environment activated: $(which python)"
echo

# Upgrade pip first
echo "Upgrading pip..."
python -m pip install --upgrade pip
echo

# Install requirements (CORRECT COMMAND)
echo "Installing requirements..."
echo "Running: pip install -r requirements.txt"
pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo
    echo "✓ Installation successful!"
    echo
    echo "You can now run:"
    echo "  python gui_converter.py"
    echo "  python converter.py --help"
else
    echo
    echo "✗ Installation failed. Please check the error messages above."
    exit 1
fi
