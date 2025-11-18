@echo off
REM Setup script for OneNote to PDF Converter (Windows)
REM This script ensures all dependencies are installed in the virtual environment

echo ========================================
echo OneNote to PDF Converter - Setup
echo ========================================
echo.

REM Check if we're in the right directory
if not exist "requirements.txt" (
    echo ERROR: requirements.txt not found!
    echo Please run this script from the one_to_pdf directory
    pause
    exit /b 1
)

REM Check Python installation
where python >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Python is not installed or not in PATH
    pause
    exit /b 1
)

echo [1/5] Checking Python version...
python --version

REM Navigate to parent directory if needed
cd ..

REM Create virtual environment if it doesn't exist
if not exist ".venv" (
    echo.
    echo [2/5] Creating virtual environment...
    python -m venv .venv
    if %ERRORLEVEL% NEQ 0 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
) else (
    echo.
    echo [2/5] Virtual environment already exists
)

REM Activate virtual environment
echo.
echo [3/5] Activating virtual environment...
call .venv\Scripts\activate.bat

REM Upgrade pip
echo.
echo [4/5] Upgrading pip...
python -m pip install --upgrade pip

REM Install dependencies
echo.
echo [5/5] Installing Python dependencies from requirements.txt...
cd one_to_pdf
pip install -r requirements.txt

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ERROR: Failed to install Python dependencies
    pause
    exit /b 1
)

REM Check for Node.js
echo.
echo [6/7] Checking Node.js installation...
where node >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo WARNING: Node.js is not installed
    echo Please install Node.js from https://nodejs.org
    echo Then run: npm install
) else (
    node --version
    echo.
    echo [7/7] Installing Node.js dependencies...
    call npm install
)

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Virtual environment is activated at: %CD%\..\.venv
echo.
echo Next steps:
echo 1. Configure your Azure credentials in config.json
echo 2. Run the GUI: python gui_converter.py
echo 3. Or use CLI: python converter.py --help
echo.
echo To activate the virtual environment later:
echo   .venv\Scripts\activate
echo.
pause
