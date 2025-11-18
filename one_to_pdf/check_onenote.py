#!/usr/bin/env python3
"""
Quick diagnostic script to check OneNote setup and access
"""

import json
import requests
from converter import OneNoteAPI

def check_onenote_access():
    """Check if OneNote is accessible and has data"""

    print("\n" + "="*60)
    print("ONENOTE ACCESS DIAGNOSTIC")
    print("="*60 + "\n")

    # Load config
    try:
        with open('config.json', 'r') as f:
            config = json.load(f)
        print("✓ Config loaded successfully")
        print(f"  Client ID: {config['onenote']['client_id'][:20]}...")
    except Exception as e:
        print(f"✗ Failed to load config: {e}")
        return

    # Initialize API
    try:
        api = OneNoteAPI()
        print("✓ OneNote API initialized")
    except Exception as e:
        print(f"✗ Failed to initialize API: {e}")
        return

    # Authenticate
    print("\nAuthenticating...")
    if api.authenticate():
        print("✓ Authentication successful!")
        print(f"  Access token obtained (length: {len(api.access_token)})")
    else:
        print("✗ Authentication failed")
        return

    # Test Graph API access
    print("\nTesting Microsoft Graph API access...")
    try:
        # Test basic user info
        response = requests.get(
            "https://graph.microsoft.com/v1.0/me",
            headers={'Authorization': f'Bearer {api.access_token}'}
        )
        if response.status_code == 200:
            user = response.json()
            print(f"✓ Connected as: {user.get('displayName', 'Unknown')} ({user.get('mail', user.get('userPrincipalName', 'N/A'))})")
        else:
            print(f"✗ Failed to get user info: {response.status_code}")
    except Exception as e:
        print(f"✗ Error getting user info: {e}")

    # Check OneNote access
    print("\nChecking OneNote access...")
    try:
        response = requests.get(
            "https://graph.microsoft.com/v1.0/me/onenote/notebooks",
            headers={'Authorization': f'Bearer {api.access_token}'}
        )

        print(f"  Response code: {response.status_code}")

        if response.status_code == 200:
            data = response.json()
            notebooks = data.get('value', [])
            print(f"✓ Successfully accessed OneNote API")
            print(f"  Found {len(notebooks)} notebook(s)")

            if notebooks:
                print("\nYour notebooks:")
                for i, nb in enumerate(notebooks, 1):
                    print(f"  {i}. {nb.get('displayName', 'Unnamed')} (ID: {nb.get('id', 'N/A')[:20]}...)")
            else:
                print("\n⚠ No notebooks found!")
                print("\nPossible reasons:")
                print("  1. You haven't created any OneNote notebooks yet")
                print("  2. OneNote isn't set up for your Microsoft account")
                print("  3. Notebooks are in a different account")

                print("\n📝 To fix:")
                print("  1. Open OneNote:")
                print("     - Web: https://www.onenote.com/notebooks")
                print("     - Desktop: Open OneNote app")
                print("  2. Create a test notebook")
                print("  3. Add a section and page")
                print("  4. Wait a few minutes for sync")
                print("  5. Run this diagnostic again")

        elif response.status_code == 404:
            print("✗ OneNote not found (404)")
            print("\n⚠ This usually means:")
            print("  1. Your Microsoft account doesn't have OneNote enabled")
            print("  2. No notebooks have been created yet")
            print("  3. OneNote service not activated for this account")

            print("\n📝 To fix:")
            print("  1. Go to: https://www.onenote.com")
            print("  2. Sign in with your Microsoft account")
            print("  3. Create a new notebook (any name)")
            print("  4. Add a section and a test page")
            print("  5. Wait 2-3 minutes for the service to initialize")
            print("  6. Run this diagnostic again")

        elif response.status_code == 403:
            print("✗ Access forbidden (403)")
            print("\n⚠ This means:")
            print("  1. Your Azure app doesn't have the right permissions")
            print("  2. Permissions weren't granted")

            print("\n📝 To fix:")
            print("  1. Go to Azure Portal → Your App → API permissions")
            print("  2. Make sure Notes.Read and Notes.Read.All are added")
            print("  3. Click 'Grant admin consent'")
            print("  4. Wait 2-3 minutes")
            print("  5. Re-authenticate (delete .cache* files)")

        else:
            print(f"✗ Unexpected error: {response.status_code}")
            print(f"  Response: {response.text[:200]}")

    except Exception as e:
        print(f"✗ Error checking OneNote: {e}")

    print("\n" + "="*60)
    print("DIAGNOSTIC COMPLETE")
    print("="*60 + "\n")

if __name__ == "__main__":
    check_onenote_access()
