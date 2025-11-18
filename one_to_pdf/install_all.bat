@echo off
REM Complete installation script for OneNote to PDF Converter (Windows)

echo ==========================================
echo OneNote to PDF - Complete Installation
echo ==========================================
echo.

cd /d "%~dp0\.."
echo Working directory: %CD%
echo.

REM Check if virtual environment exists
if not exist ".venv" (
    echo Creating virtual environment...
    python -m venv .venv
    if errorlevel 1 (
        echo Failed to create virtual environment
        pause
        exit /b 1
    )
    echo Virtual environment created
)

echo.
echo Activating virtual environment...
call .venv\Scripts\activate.bat

echo Using Python: %VIRTUAL_ENV%\Scripts\python.exe
python --version
echo.

REM Upgrade pip
echo [1/4] Upgrading pip...
python -m pip install --upgrade pip -q
echo Pip upgraded
echo.

REM Install Python dependencies
cd one_to_pdf
echo [2/4] Installing Python dependencies...
where uv >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo Using UV (fast installer)...
    uv pip install -r requirements.txt
) else (
    echo Using pip...
    pip install -r requirements.txt
)

if errorlevel 1 (
    echo Failed to install Python dependencies
    pause
    exit /b 1
)
echo Python dependencies installed
echo.

REM Install Playwright browsers
echo [3/4] Installing Playwright browsers...
python -m playwright install chromium --with-deps
if errorlevel 1 (
    echo Trying without system dependencies...
    python -m playwright install chromium
)
echo Playwright browsers installed
echo.

REM Install Node.js dependencies
echo [4/4] Installing Node.js dependencies...
where node >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    node --version
    call npm install
    echo Node.js dependencies installed
) else (
    echo Node.js not found. Please install from https://nodejs.org
    echo Then run: npm install
)

echo.
echo ==========================================
echo Installation Complete!
echo ==========================================
echo.
echo Virtual environment: %CD%\..\.venv
echo Python: %VIRTUAL_ENV%\Scripts\python.exe
echo.
echo Next steps:
echo   1. Configure Azure credentials in config.json
echo   2. Run: python gui_converter.py
echo   3. Or: python converter.py --help
echo.
echo To activate virtual environment in future:
echo   .venv\Scripts\activate
echo.
pause
