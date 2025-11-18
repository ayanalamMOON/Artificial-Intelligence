@echo off
REM Quick start script - Runs the GUI with proper virtual environment

cd /d "%~dp0"

if not exist "..\\.venv\\Scripts\\activate.bat" (
    echo Virtual environment not found! Please run setup.bat first.
    pause
    exit /b 1
)

call "..\\.venv\\Scripts\\activate.bat"
python gui_converter.py

pause
