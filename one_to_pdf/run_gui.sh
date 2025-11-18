#!/bin/bash
# Quick start script - Runs the GUI with proper virtual environment

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

if [ ! -f "../.venv/bin/activate" ] && [ ! -f "../.venv/Scripts/activate" ]; then
    echo "Virtual environment not found! Please run setup.sh first."
    exit 1
fi

# Try Linux/Mac activation first, then Windows
if [ -f "../.venv/bin/activate" ]; then
    source ../.venv/bin/activate
else
    source ../.venv/Scripts/activate
fi

python gui_converter.py
