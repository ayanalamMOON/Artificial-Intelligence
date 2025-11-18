#!/bin/bash
# Quick setup helper - Opens Azure Portal and checks configuration

echo "========================================"
echo "Azure Credentials Setup Helper"
echo "========================================"
echo ""

# Check if config.json exists
if [ ! -f "config.json" ]; then
    echo "❌ config.json not found!"
    echo "   Make sure you're in the one_to_pdf directory"
    exit 1
fi

echo "Step 1: Opening Azure Portal..."
echo ""
echo "📋 You need to:"
echo "   1. Sign in to Azure Portal"
echo "   2. Go to Azure Active Directory"
echo "   3. Click 'App registrations'"
echo "   4. Click '+ New registration'"
echo ""
echo "Opening browser in 3 seconds..."
sleep 3

# Open Azure Portal
if command -v xdg-open &> /dev/null; then
    xdg-open "https://portal.azure.com/#view/Microsoft_AAD_RegisteredApps/ApplicationsListBlade" &
elif command -v open &> /dev/null; then
    open "https://portal.azure.com/#view/Microsoft_AAD_RegisteredApps/ApplicationsListBlade" &
elif command -v start &> /dev/null; then
    start "https://portal.azure.com/#view/Microsoft_AAD_RegisteredApps/ApplicationsListBlade" &
else
    echo "Please open this URL manually:"
    echo "https://portal.azure.com/#view/Microsoft_AAD_RegisteredApps/ApplicationsListBlade"
fi

echo ""
echo "========================================"
echo "Step 2: After creating your app..."
echo "========================================"
echo ""
echo "You'll need to:"
echo ""
echo "1. Copy your Application (client) ID"
echo "   It looks like: 12345678-1234-1234-1234-123456789abc"
echo ""
echo "2. Add API permissions:"
echo "   - Notes.Read"
echo "   - Notes.Read.All"
echo ""
echo "3. Grant admin consent"
echo ""
echo "Then run this script to update config.json:"
echo ""

# Check current config
CLIENT_ID=$(grep -o '"client_id": *"[^"]*"' config.json | sed 's/"client_id": *"\([^"]*\)"/\1/')

if [ "$CLIENT_ID" == "YOUR_CLIENT_ID" ] || [ -z "$CLIENT_ID" ]; then
    echo "Current status: ❌ Not configured"
    echo ""
    echo "Enter your Application (client) ID (or press Enter to skip):"
    read -r NEW_CLIENT_ID

    if [ ! -z "$NEW_CLIENT_ID" ]; then
        # Update config.json (works on Linux/Mac/Git Bash)
        if command -v sed &> /dev/null; then
            sed -i.bak "s/\"client_id\": *\"[^\"]*\"/\"client_id\": \"$NEW_CLIENT_ID\"/" config.json
            echo ""
            echo "✅ config.json updated!"
            rm -f config.json.bak
        else
            echo ""
            echo "Please manually update config.json:"
            echo "Replace YOUR_CLIENT_ID with: $NEW_CLIENT_ID"
        fi
    fi
else
    echo "Current status: ✅ Configured"
    echo "Client ID: $CLIENT_ID"
    echo ""
    echo "To change it, edit config.json manually"
fi

echo ""
echo "========================================"
echo "Step 3: Test your configuration"
echo "========================================"
echo ""
echo "Run this to test:"
echo "  python gui_converter.py"
echo ""
echo "Or:"
echo "  python converter.py --help"
echo ""
echo "See AZURE_SETUP_GUIDE.md for detailed instructions"
echo ""
