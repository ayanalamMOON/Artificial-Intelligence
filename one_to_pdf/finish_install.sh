#!/bin/bash
# Run this to complete the installation after Python packages are installed

echo "Completing OneNote to PDF Installation"
echo "======================================"
echo ""

# Navigate to project root
cd "$(dirname "$0")/.."

# Use the venv Python directly
VENV_PYTHON=".venv/Scripts/python"
if [ ! -f "$VENV_PYTHON" ]; then
    VENV_PYTHON=".venv/bin/python"
fi

echo "Using Python: $VENV_PYTHON"
$VENV_PYTHON --version
echo ""

# Install Playwright browsers
echo "[1/2] Installing Playwright browsers..."
cd one_to_pdf
../$VENV_PYTHON -m playwright install chromium

if [ $? -eq 0 ]; then
    echo "✓ Playwright browsers installed"
else
    echo "⚠ Installation had issues, but continuing..."
fi

echo ""

# Install Node.js dependencies
echo "[2/2] Installing Node.js dependencies..."
if command -v npm &> /dev/null; then
    npm install
    echo "✓ Node.js dependencies installed"
else
    echo "⚠ Node.js not found"
    echo "Install Node.js from: https://nodejs.org"
fi

echo ""
echo "======================================"
echo "✓ Installation Complete!"
echo "======================================"
echo ""
echo "Ready to use! Run:"
echo "  python gui_converter.py"
echo ""
