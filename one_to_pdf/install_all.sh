#!/bin/bash
# Complete installation script for OneNote to PDF Converter
# This ensures everything uses the virtual environment

echo "=========================================="
echo "OneNote to PDF - Complete Installation"
echo "=========================================="
echo ""

# Get the script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR/.."

echo "Working directory: $(pwd)"
echo ""

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "❌ Virtual environment not found at .venv"
    echo ""
    echo "Creating virtual environment..."
    python -m venv .venv
    if [ $? -ne 0 ]; then
        echo "❌ Failed to create virtual environment"
        exit 1
    fi
    echo "✓ Virtual environment created"
fi

echo ""
echo "Activating virtual environment..."

# Activate virtual environment
if [ -f ".venv/Scripts/activate" ]; then
    source .venv/Scripts/activate
elif [ -f ".venv/bin/activate" ]; then
    source .venv/bin/activate
else
    echo "❌ Could not find activation script"
    exit 1
fi

echo "✓ Using Python: $(which python)"
echo "✓ Python version: $(python --version)"
echo ""

# Upgrade pip
echo "[1/4] Upgrading pip..."
python -m pip install --upgrade pip -q
echo "✓ Pip upgraded"
echo ""

# Install Python dependencies
cd one_to_pdf
echo "[2/4] Installing Python dependencies..."
if command -v uv &> /dev/null; then
    echo "Using UV (fast installer)..."
    uv pip install -r requirements.txt
else
    echo "Using pip..."
    pip install -r requirements.txt
fi

if [ $? -ne 0 ]; then
    echo "❌ Failed to install Python dependencies"
    exit 1
fi
echo "✓ Python dependencies installed"
echo ""

# Install Playwright browsers
echo "[3/4] Installing Playwright browsers..."
python -m playwright install chromium --with-deps
if [ $? -ne 0 ]; then
    echo "⚠ Playwright browser installation had issues, trying without deps..."
    python -m playwright install chromium
fi
echo "✓ Playwright browsers installed"
echo ""

# Install Node.js dependencies
echo "[4/4] Installing Node.js dependencies..."
if command -v node &> /dev/null; then
    echo "Node version: $(node --version)"
    npm install
    if [ $? -eq 0 ]; then
        echo "✓ Node.js dependencies installed"
    else
        echo "⚠ Node.js dependency installation had issues"
    fi
else
    echo "⚠ Node.js not found. Please install from https://nodejs.org"
    echo "  Then run: npm install"
fi

echo ""
echo "=========================================="
echo "✓ Installation Complete!"
echo "=========================================="
echo ""
echo "Virtual environment: $(pwd)/../.venv"
echo "Python: $(which python)"
echo ""
echo "Next steps:"
echo "  1. Configure Azure credentials in config.json"
echo "  2. Run: python gui_converter.py"
echo "  3. Or: python converter.py --help"
echo ""
echo "To activate virtual environment in future:"
echo "  source .venv/Scripts/activate  # Git Bash/Windows"
echo "  source .venv/bin/activate      # Linux/Mac"
echo ""
