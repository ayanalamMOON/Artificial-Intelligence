# Setup with UV (faster package installer)

# UV is a fast Python package installer written in Rust
# Install uv first: https://github.com/astral-sh/uv

# Quick setup with uv
cd one_to_pdf

# Create virtual environment with uv
uv venv ../.venv

# Activate the virtual environment
# On Windows (Git Bash):
source ../.venv/Scripts/activate

# On Linux/Mac:
# source ../.venv/bin/activate

# Install dependencies with uv (much faster than pip)
uv pip install -r requirements.txt

# Install Node.js dependencies
npm install

# Install Playwright browsers
playwright install chromium
