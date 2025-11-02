@echo off
title Medical Expert System - GUI Launcher
echo.
echo ========================================
echo   Medical Expert System - GUI
echo   Symbolic AI for Medical Diagnosis
echo ========================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.7 or later
    pause
    exit /b 1
)

echo Starting Medical Expert System GUI...
echo.

REM Launch the GUI application
python launch_gui.py

if errorlevel 1 (
    echo.
    echo An error occurred while starting the application.
    pause
)

echo.
echo Thank you for using Medical Expert System!
pause
