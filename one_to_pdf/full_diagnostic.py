#!/usr/bin/env python3
"""
Comprehensive OneNote diagnostic - checks all possible locations
"""

import json
import msal
import requests

print("\n" + "="*70)
print("COMPREHENSIVE ONENOTE DIAGNOSTIC")
print("="*70 + "\n")

# Load config
with open('config.json', 'r') as f:
    config = json.load(f)['onenote']

print("✓ Config loaded")

# Authenticate
print("\nAuthenticating...")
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
headers = {'Authorization': f'Bearer {token}'}

# Check user
print("\n" + "="*70)
print("1. USER INFORMATION")
print("="*70)
response = requests.get("https://graph.microsoft.com/v1.0/me", headers=headers)
if response.status_code == 200:
    user = response.json()
    print(f"✓ Name: {user.get('displayName')}")
    print(f"  Email: {user.get('mail') or user.get('userPrincipalName')}")
    print(f"  ID: {user.get('id')}")
else:
    print(f"✗ Failed: {response.status_code}")

# Try all OneNote endpoints
print("\n" + "="*70)
print("2. ONENOTE API ENDPOINTS")
print("="*70)

endpoints = [
    "https://graph.microsoft.com/v1.0/me/onenote/notebooks",
    "https://graph.microsoft.com/beta/me/onenote/notebooks",
    "https://graph.microsoft.com/v1.0/me/onenote",
    "https://www.onenote.com/api/v1.0/me/notes/notebooks",
]

for url in endpoints:
    print(f"\nTrying: {url}")
    try:
        response = requests.get(url, headers=headers)
        print(f"  Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            if 'value' in data:
                print(f"  ✓ Found {len(data['value'])} notebooks")
                for nb in data['value'][:3]:
                    print(f"    • {nb.get('displayName', 'Unnamed')}")
            else:
                print(f"  Response keys: {list(data.keys())}")
        else:
            print(f"  Error: {response.text[:100]}")
    except Exception as e:
        print(f"  Exception: {e}")

# Check OneDrive
print("\n" + "="*70)
print("3. ONEDRIVE LOCATIONS")
print("="*70)

onedrive_paths = [
    "/me/drive/root/children",
    "/me/drive/root:/Documents",
    "/me/drive/root:/OneNote",
    "/me/drive/special/documents",
]

for path in onedrive_paths:
    url = f"https://graph.microsoft.com/v1.0{path}"
    print(f"\nTrying: {path}")
    try:
        response = requests.get(url, headers=headers)
        print(f"  Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            if 'value' in data:
                items = data['value']
                print(f"  ✓ Found {len(items)} items")
                # Look for .one files
                onenote_files = [i for i in items if i.get('name', '').endswith('.one')]
                if onenote_files:
                    print(f"  ✓ OneNote files found:")
                    for item in onenote_files[:3]:
                        print(f"    • {item['name']}")
            elif 'children' in data:
                items = data['children']
                print(f"  ✓ Found {len(items)} items")
            else:
                print(f"  Response keys: {list(data.keys())}")
        else:
            print(f"  Error: {response.text[:100]}")
    except Exception as e:
        print(f"  Exception: {e}")

# Check if OneNote service exists
print("\n" + "="*70)
print("4. ONENOTE SERVICE CHECK")
print("="*70)

print("\nChecking if OneNote service is active...")
response = requests.get(
    "https://graph.microsoft.com/v1.0/me/onenote",
    headers=headers
)
print(f"Status: {response.status_code}")
if response.status_code == 200:
    print("✓ OneNote service is active")
elif response.status_code == 404:
    print("✗ OneNote service not found (404)")
    print("\n⚠ THIS IS THE PROBLEM!")
    print("\nYour account has never used OneNote through Microsoft's online service.")
    print("\nTO FIX:")
    print("1. Open: https://www.onenote.com")
    print("2. Sign in with: ayanalam416_gmail.com#EXT#@ayanalam416gmail.onmicrosoft.com")
    print("3. Click 'New Notebook' or open an existing one")
    print("4. Add a test page with some text")
    print("5. Wait 2-3 minutes")
    print("6. Run this diagnostic again")
else:
    print(f"Response: {response.text[:200]}")

# Check Microsoft 365 subscription
print("\n" + "="*70)
print("5. MICROSOFT 365 / SUBSCRIPTION CHECK")
print("="*70)

print("\nChecking licenses...")
response = requests.get(
    "https://graph.microsoft.com/v1.0/me/licenseDetails",
    headers=headers
)
if response.status_code == 200:
    licenses = response.json().get('value', [])
    print(f"✓ Found {len(licenses)} license(s)")
    for lic in licenses:
        print(f"  • {lic.get('skuPartNumber', 'Unknown')}")
else:
    print(f"Status: {response.status_code}")

print("\n" + "="*70)
print("DIAGNOSTIC COMPLETE")
print("="*70)

print("\n📋 SUMMARY:")
print("If you see 404 errors for all OneNote endpoints:")
print("→ Your Microsoft account has OneNote permissions but no OneNote data")
print("→ You need to initialize OneNote by creating a notebook at onenote.com")
print("\nIf OneDrive shows .one files:")
print("→ You have OneNote data locally but not synced to cloud")
print("→ Use OneNote desktop app to sync to cloud")
