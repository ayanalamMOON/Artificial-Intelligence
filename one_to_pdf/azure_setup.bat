@echo off
REM Quick setup helper for Windows - Opens Azure Portal and checks configuration

echo ========================================
echo Azure Credentials Setup Helper
echo ========================================
echo.

REM Check if config.json exists
if not exist "config.json" (
    echo ❌ config.json not found!
    echo    Make sure you're in the one_to_pdf directory
    pause
    exit /b 1
)

echo Step 1: Opening Azure Portal...
echo.
echo 📋 You need to:
echo    1. Sign in to Azure Portal
echo    2. Go to Azure Active Directory
echo    3. Click 'App registrations'
echo    4. Click '+ New registration'
echo.
echo Opening browser in 3 seconds...
timeout /t 3 /nobreak >nul

REM Open Azure Portal
start https://portal.azure.com/#view/Microsoft_AAD_RegisteredApps/ApplicationsListBlade

echo.
echo ========================================
echo Step 2: After creating your app...
echo ========================================
echo.
echo You'll need to:
echo.
echo 1. Copy your Application (client) ID
echo    It looks like: 12345678-1234-1234-1234-123456789abc
echo.
echo 2. Add API permissions:
echo    - Notes.Read
echo    - Notes.Read.All
echo.
echo 3. Grant admin consent
echo.
echo 4. Copy the Client ID and paste it below
echo.

REM Check current config
findstr /C:"client_id" config.json | findstr /C:"YOUR_CLIENT_ID" >nul
if %ERRORLEVEL% EQU 0 (
    echo Current status: ❌ Not configured
    echo.
    set /p NEW_CLIENT_ID="Enter your Application (client) ID (or press Enter to skip): "

    if not "!NEW_CLIENT_ID!"=="" (
        REM Create a simple Python script to update JSON
        echo import json > update_config.py
        echo with open('config.json', 'r') as f: >> update_config.py
        echo     config = json.load(f) >> update_config.py
        echo config['onenote']['client_id'] = '!NEW_CLIENT_ID!' >> update_config.py
        echo with open('config.json', 'w') as f: >> update_config.py
        echo     json.dump(config, f, indent=4) >> update_config.py

        python update_config.py
        del update_config.py

        echo.
        echo ✅ config.json updated!
    )
) else (
    echo Current status: ✅ Configured
    echo.
    echo To change it, edit config.json manually
)

echo.
echo ========================================
echo Step 3: Test your configuration
echo ========================================
echo.
echo Run this to test:
echo   python gui_converter.py
echo.
echo Or:
echo   python converter.py --help
echo.
echo See AZURE_SETUP_GUIDE.md for detailed instructions
echo.
pause
