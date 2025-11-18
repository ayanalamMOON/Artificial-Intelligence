# 🔧 Troubleshooting: "redirect_uri" Error

## The Error

```
invalid_request: The provided request must include a 'redirect_uri' input parameter.
```

## What This Means

Your Azure app registration is configured as a **Web Application** instead of a **Mobile/Desktop Application**. Device code flow (which we use) doesn't normally need a redirect_uri, but Azure is asking for it because the app type is wrong.

## Solution: Reconfigure Azure App

You have **TWO options**:

---

## ✅ Option 1: Fix Existing App (Recommended - 5 minutes)

### Step 1: Open Azure Portal
1. Go to: https://portal.azure.com
2. Navigate to: **Azure Active Directory** → **App registrations**
3. Click on your app: **"OneNote to PDF Converter"**

### Step 2: Check Current Configuration
1. Click **Authentication** in the left menu
2. Look at **Platform configurations**

### Step 3: Remove Web Platform (if present)
If you see "Web" platform listed:
1. Click the **trash/delete icon** next to it
2. Click **Save**

### Step 4: Add Mobile/Desktop Platform
1. Click **+ Add a platform**
2. Select **Mobile and desktop applications**
3. Check BOTH boxes:
   - ✅ `https://login.microsoftonline.com/common/oauth2/nativeclient`
   - ✅ `http://localhost`
4. Click **Configure**

### Step 5: Enable Public Client Flows
1. Scroll down to **Advanced settings**
2. Find **"Allow public client flows"**
3. Toggle to **Yes**
4. Click **Save** at the top

### Step 6: Verify Your Configuration

You should see:

```
Platform configurations
└── Mobile and desktop applications
    ├── ✓ https://login.microsoftonline.com/common/oauth2/nativeclient
    └── ✓ http://localhost

Advanced settings
└── Allow public client flows: Yes
```

**NOT:**
```
Platform configurations
└── Web  ← WRONG! Delete this!
```

### Step 7: Wait & Test
1. **Wait 2-3 minutes** for Azure to update
2. Run: `python gui_converter.py`

---

## 🆕 Option 2: Create Fresh App (10 minutes)

If Option 1 doesn't work, start over with correct settings:

### Step 1: Delete Old App
1. Azure Portal → Azure Active Directory → App registrations
2. Find your app → Click it
3. Click **Delete** at the top
4. Confirm deletion

### Step 2: Create New App Registration
1. Click **+ New registration**
2. **Name:** `OneNote to PDF Converter v2`
3. **Supported account types:** "Accounts in any organizational directory and personal Microsoft accounts"
4. **Redirect URI:**
   - Platform dropdown: Select **Mobile and desktop applications**
   - URI: `http://localhost`
5. Click **Register**

### Step 3: Configure Platform (Critical!)
1. Go to **Authentication** (left menu)
2. Under **Platform configurations** → **Mobile and desktop applications**
3. Make sure these are checked:
   - ✅ `https://login.microsoftonline.com/common/oauth2/nativeclient`
   - ✅ `http://localhost`
4. Scroll to **Advanced settings**
5. Set **Allow public client flows** to **Yes**
6. Click **Save**

### Step 4: Add API Permissions
1. Click **API permissions** (left menu)
2. Click **+ Add a permission**
3. Select **Microsoft Graph**
4. Select **Delegated permissions**
5. Search for "Notes" and add:
   - ✅ Notes.Read
   - ✅ Notes.Read.All
6. Click **Add permissions**
7. Click **Grant admin consent** (if available)

### Step 5: Get New Client ID
1. Go to **Overview**
2. Copy the **Application (client) ID**
3. Update `config.json`:

```json
{
  "onenote": {
    "client_id": "YOUR_NEW_CLIENT_ID_HERE",
    "client_secret": "",
    "tenant_id": "common",
    "redirect_uri": "http://localhost",
    "scopes": ["Notes.Read", "Notes.Read.All"]
  }
}
```

### Step 6: Test
```bash
python gui_converter.py
```

---

## 🎯 Quick Diagnostic

Run this to check your configuration:

```bash
python -c "import json; config = json.load(open('config.json')); print(f'Client ID: {config[\"onenote\"][\"client_id\"]}')"
```

Should show your client ID. If it looks right, the problem is in Azure configuration.

---

## Common Mistakes That Cause This Error

❌ **WRONG:** Creating app as "Web" application
✅ **RIGHT:** Creating app as "Mobile and desktop applications"

❌ **WRONG:** Not setting "Allow public client flows" to Yes
✅ **RIGHT:** Setting "Allow public client flows" to Yes

❌ **WRONG:** Using Application permissions instead of Delegated
✅ **RIGHT:** Using Delegated permissions

❌ **WRONG:** Not adding redirect URIs
✅ **RIGHT:** Adding both nativeclient and localhost URIs

---

## What Should Happen After Fix

When authentication works correctly, you'll see:

```
============================================================
MICROSOFT AUTHENTICATION REQUIRED
============================================================

1. Open your browser and go to: https://microsoft.com/devicelogin
2. Enter this code: ABC12-XYZ

   Device Code: ABC12-XYZ
   URL: https://microsoft.com/devicelogin

3. Sign in with your Microsoft account
4. Return here - the app will continue automatically
============================================================
```

Then:
1. Open https://microsoft.com/devicelogin in your browser
2. Enter the code shown (e.g., ABC12-XYZ)
3. Sign in with your Microsoft account
4. Grant permissions
5. Return to terminal - app continues automatically

---

## Still Not Working?

### Check Azure Status
1. Go to Azure Portal
2. Click your app → Overview
3. Verify:
   - Application type shows correct type
   - Client ID matches config.json
   - App is not disabled

### Clear Cache
```bash
cd one_to_pdf
rm -f .cache*  # Linux/Mac
del .cache*    # Windows PowerShell
```

### Enable Debug Logging
In your terminal before running:

```bash
export MSAL_LOGGING_LEVEL=DEBUG  # Linux/Mac
set MSAL_LOGGING_LEVEL=DEBUG     # Windows
python gui_converter.py
```

This will show detailed MSAL authentication logs.

### Check Network
Device code flow requires internet access to:
- `login.microsoftonline.com`
- `graph.microsoft.com`

Make sure these aren't blocked by firewall.

---

## Summary Checklist

Before running `python gui_converter.py`:

- [ ] Azure app is type "Mobile and desktop applications" (not Web)
- [ ] Redirect URIs include both nativeclient and localhost
- [ ] "Allow public client flows" is set to Yes
- [ ] API permissions include Notes.Read and Notes.Read.All
- [ ] Permissions are granted (green checkmarks)
- [ ] client_id in config.json matches Azure app
- [ ] tenant_id is "common"
- [ ] Waited 2-3 minutes after Azure changes

---

## Need More Help?

1. Check the Azure setup guide: `AZURE_SETUP_GUIDE.md`
2. Look at the platform-specific redirect URIs in Azure → Authentication
3. Make sure you're using a personal Microsoft account (not work/school if app is set for personal only)

Once configured correctly, authentication will work smoothly! 🚀
