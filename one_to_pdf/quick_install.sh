#!/bin/bash
# Quick install fix - fixes the "pip install -t" error

cd "$(dirname "$0")"

# Activate venv
source ../.venv/Scripts/activate

# Correct pip install command
echo "Installing dependencies with correct command..."
pip install -r requirements.txt

echo ""
echo "Done! Virtual environment: $(which python)"
