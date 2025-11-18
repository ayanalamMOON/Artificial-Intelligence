#!/usr/bin/env python3
"""
Simple OneNote access check without dependencies
"""

import json
import msal
import requests

print("\n" + "="*60)
print("ONENOTE ACCESS DIAGNOSTIC")
print("="*60 + "\n")

# Load config
with open('config.json', 'r') as f:
    config = json.load(f)['onenote']

print("✓ Config loaded")
print(f"  Client ID: {config['client_id'][:20]}...")

# Authenticate
print("\n1. Authenticating...")
app = msal.PublicClientApplication(
    config['client_id'],
    authority=f"https://login.microsoftonline.com/{config['tenant_id']}"
)

accounts = app.get_accounts()
if accounts:
    result = app.acquire_token_silent(config['scopes'], account=accounts[0])
else:
    result = None

if not result:
    flow = app.initiate_device_flow(scopes=config['scopes'])
    print(f"\nGo to: {flow['verification_uri']}")
    print(f"Enter code: {flow['user_code']}\n")
    result = app.acquire_token_by_device_flow(flow)

if 'access_token' not in result:
    print("✗ Authentication failed!")
    exit(1)

print("✓ Authentication successful!")
token = result['access_token']

# Check user
print("\n2. Checking user identity...")
response = requests.get(
    "https://graph.microsoft.com/v1.0/me",
    headers={'Authorization': f'Bearer {token}'}
)
if response.status_code == 200:
    user = response.json()
    print(f"✓ Logged in as: {user.get('displayName', 'Unknown')}")
    print(f"  Email: {user.get('mail') or user.get('userPrincipalName', 'N/A')}")
else:
    print(f"✗ Failed to get user: {response.status_code}")

# Check OneNote
print("\n3. Checking OneNote notebooks...")
response = requests.get(
    "https://graph.microsoft.com/v1.0/me/onenote/notebooks",
    headers={'Authorization': f'Bearer {token}'}
)

print(f"  Status: {response.status_code}")

if response.status_code == 200:
    data = response.json()
    notebooks = data.get('value', [])
    print(f"✓ Found {len(notebooks)} notebook(s)")

    if notebooks:
        print("\nYour notebooks:")
        for nb in notebooks:
            print(f"  • {nb['displayName']}")
    else:
        print("\n⚠ No notebooks found!")
        print("\n📝 TO FIX:")
        print("  1. Open: https://www.onenote.com")
        print("  2. Create a new notebook")
        print("  3. Add a test page")
        print("  4. Wait 2-3 minutes")
        print("  5. Run this check again")

elif response.status_code == 404:
    print("✗ OneNote not found (404)")
    print("\n⚠ This means OneNote isn't set up for your account!")
    print("\n📝 TO FIX:")
    print("  1. Open: https://www.onenote.com")
    print("  2. Sign in with your Microsoft account")
    print("  3. Create your first notebook")
    print("  4. Add a section and page")
    print("  5. Wait 2-3 minutes for sync")
    print("  6. Run this check again")
    print("\nNote: OneNote needs to be initialized before the API works!")

else:
    print(f"✗ Error: {response.status_code}")
    print(f"  {response.text[:200]}")

print("\n" + "="*60)
