#!/usr/bin/env python3
"""
Quick check for guest account and OneNote access
"""

import json
import msal
import requests

# Load config
with open('config.json', 'r') as f:
    config = json.load(f)['onenote']

print("Authenticating...")
app = msal.PublicClientApplication(
    config['client_id'],
    authority=f"https://login.microsoftonline.com/{config['tenant_id']}"
)

accounts = app.get_accounts()
result = app.acquire_token_silent(config['scopes'], account=accounts[0]) if accounts else None

if not result:
    print("Need to re-authenticate...")
    exit(1)

token = result['access_token']
headers = {'Authorization': f'Bearer {token}'}

# Check account type
print("\n=== ACCOUNT INFORMATION ===")
response = requests.get("https://graph.microsoft.com/v1.0/me", headers=headers)
if response.status_code == 200:
    user = response.json()
    print(f"Display Name: {user.get('displayName')}")
    print(f"UPN: {user.get('userPrincipalName')}")
    print(f"Mail: {user.get('mail')}")
    print(f"User Type: {user.get('userType', 'Member')}")
    print(f"Account Enabled: {user.get('accountEnabled')}")
    
    # Check if guest/external
    upn = user.get('userPrincipalName', '')
    if '#EXT#' in upn:
        print("\n⚠ ISSUE FOUND: This is a GUEST/EXTERNAL account!")
        print("\nGuest accounts often cannot access OneNote through Graph API.")
        print("\nSOLUTIONS:")
        print("\n1. Use your NATIVE Microsoft account:")
        print("   - Sign out and sign in with: ayanalam416@gmail.com")
        print("   - NOT the #EXT# version")
        print("\n2. Or create a new Azure app using your personal account:")
        print("   - Go to: https://portal.azure.com")
        print("   - Sign in with: ayanalam416@gmail.com (your Gmail)")
        print("   - Create a new app registration")
        print("   - Use that client_id instead")

# Try to get original email
print("\n=== CHECKING ONENOTE ACCESS ===")
response = requests.get(
    "https://graph.microsoft.com/v1.0/me/onenote",
    headers=headers
)
print(f"OneNote service status: {response.status_code}")

if response.status_code == 404:
    print("✗ OneNote not accessible")
    print("\nPossible reasons:")
    print("1. Guest/External account (most likely)")
    print("2. OneNote not initialized")
    print("3. Tenant doesn't allow guest OneNote access")
elif response.status_code == 200:
    print("✓ OneNote accessible!")
else:
    print(f"Response: {response.text[:200]}")

print("\n=== RECOMMENDATION ===")
print("\nThe '#EXT#' in your email means you're a guest in a tenant.")
print("Guest accounts typically don't have OneNote API access.")
print("\nTO FIX:")
print("1. Delete current Azure app (or keep it)")
print("2. Go to: https://portal.azure.com")
print("3. Sign OUT completely")
print("4. Sign IN with: ayanalam416@gmail.com (your actual Gmail)")
print("5. Create NEW app registration")
print("6. Copy NEW client_id")
print("7. Update config.json with new client_id and tenant_id: 'common'")
print("8. Clear cache: rm .cache*")
print("9. Run converter again")
