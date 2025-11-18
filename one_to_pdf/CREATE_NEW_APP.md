# ⚠️ FINAL FIX: Create New Azure App with Correct Settings

## Why Previous Attempts Failed

Your current Azure app is fundamentally configured as a **web application** that uses OAuth redirect flow. Even after adding mobile/desktop platform, Azure remembers the original configuration type.

**The ONLY solution: Create a completely NEW app with correct settings from the start.**

---

## 🎯 CREATE NEW APP (10 minutes - Will Fix Everything!)

### Step 1: Delete Current App

1. Go to https://portal.azure.com
2. Navigate: **Azure Active Directory** → **App registrations**
3. Find your app: "OneNote to PDF Converter" (or similar)
4. Click on it → Click **Delete** at top → **Confirm**

### Step 2: Create NEW App with Correct Type

1. Click **+ New registration**

2. Fill in the form:
   - **Name**: `OneNote PDF Converter v2`
   - **Supported account types**: Select "Accounts in any organizational directory and personal Microsoft accounts (Personal Microsoft accounts, Skype, Xbox)"
   - **Redirect URI**: **LEAVE COMPLETELY BLANK** - Don't select any platform, don't add any URI

3. Click **Register**

### Step 3: Enable Public Client (CRITICAL!)

Immediately after creation:

1. In the left menu, click **Authentication**

2. Scroll down to **Advanced settings** section

3. Find **"Allow public client flows"**

4. Toggle it to **Yes**

5. **Click Save** at the top

**DO NOT add any platform configurations yet!**

### Step 4: Add Device Code Support

1. Still on **Authentication** page

2. Click **+ Add a platform**

3. Select **Mobile and desktop applications**

4. In the checkboxes, **ONLY select**:
   - ✅ `https://login.microsoftonline.com/common/oauth2/nativeclient`
   - ⬜ Leave ALL other boxes unchecked (especially http://localhost!)

5. Click **Configure**

### Step 5: Verify Authentication Settings

Your Authentication page should now show:

```
Platform configurations
└── Mobile and desktop applications
    └── Redirect URIs:
        └── https://login.microsoftonline.com/common/oauth2/nativeclient

Supported account types
└── Accounts in any organizational directory (Any Microsoft Entra ID tenant - Multitenant) and personal Microsoft accounts (e.g. Skype, Xbox)

Advanced settings
└── Allow public client flows: Yes
    └── Enable the following mobile and desktop flows: Yes
```

**Verify NO other redirect URIs are listed!**

### Step 6: Add API Permissions

1. Click **API permissions** in left menu

2. You should see "Microsoft Graph" with "User.Read" already there (default)

3. Click **+ Add a permission**

4. Select **Microsoft Graph**

5. Select **Delegated permissions** (NOT Application permissions!)

6. In search box, type "Notes"

7. Expand "Notes" and check:
   - ✅ **Notes.Read**
   - ✅ **Notes.Read.All**

8. Click **Add permissions**

9. If you see "Grant admin consent" button, click it and confirm

You should see green checkmarks next to all permissions.

### Step 7: Get Your New Client ID

1. Click **Overview** in left menu

2. Find **Application (client) ID** - looks like: `12345678-abcd-1234-abcd-123456789012`

3. **Copy this ID**

### Step 8: Update config.json

Open `config.json` and update it with your NEW client ID:

```json
{
    "onenote": {
        "client_id": "PASTE_YOUR_NEW_CLIENT_ID_HERE",
        "client_secret": "",
        "tenant_id": "common",
        "scopes": [
            "Notes.Read",
            "Notes.Read.All"
        ]
    },
    "rendering": {
        "default_width": 1600,
        "default_height": 2400,
        "auto_detect_width": true,
        "max_width": 3000,
        "preserve_aspect_ratio": true,
        "scale_factor": 2,
        "quality": "high"
    },
    "pdf": {
        "margin_top": 20,
        "margin_bottom": 20,
        "margin_left": 20,
        "margin_right": 20,
        "compression": true,
        "embed_fonts": true
    },
    "performance": {
        "use_cache": true,
        "parallel_processing": true,
        "max_workers": 4
    },
    "output": {
        "default_directory": "./output",
        "filename_pattern": "{notebook}_{section}_{page}_{timestamp}.pdf",
        "overwrite": false
    }
}
```

**Note:** NO `redirect_uri` field!

### Step 9: Clear Any Cache

```bash
cd one_to_pdf
# Windows PowerShell or CMD
del .cache* 2>nul

# Or if using bash
rm -f .cache*
```

### Step 10: Test!

```bash
python gui_converter.py
```

---

## ✅ What You Should See (After Successful Fix)

```
2025-11-05 10:XX:XX,XXX - INFO - Initializing authentication with client_id: 12345678...

============================================================
MICROSOFT AUTHENTICATION REQUIRED
============================================================

1. Open your browser and go to: https://microsoft.com/devicelogin
2. Enter this code: ABCD1234

   Device Code: ABCD1234
   URL: https://microsoft.com/devicelogin

3. Sign in with your Microsoft account
4. Return here - the app will continue automatically
============================================================

Waiting for authentication...
```

Then:
1. **Open** https://microsoft.com/devicelogin in a browser
2. **Enter** the code (e.g., ABCD1234)
3. **Sign in** with your Microsoft account
4. **Grant permissions** when asked
5. **Close browser** and return to terminal
6. App says: "Authentication successful" ✅

**You should NOT see any localhost or nativeclient URL in your browser!**

---

## Why This Works

### Old App (Wrong):
- Created as general/web app
- Azure defaults to OAuth redirect flow
- Tries to redirect browser after auth
- Causes redirect errors

### New App (Correct):
- Created as public client from start
- "Allow public client flows" enabled immediately
- Only nativeclient redirect URI
- Device code flow works perfectly

---

## Critical Differences

| Setting              | Old App (Broken)     | New App (Works)                            |
| -------------------- | -------------------- | ------------------------------------------ |
| Initial redirect URI | Set during creation  | Left blank during creation                 |
| Platform type        | Added after creation | Added properly after enabling public flows |
| Public client flows  | Added later          | Enabled BEFORE adding platform             |
| Additional URIs      | localhost also added | ONLY nativeclient                          |

---

## Verification Checklist

Before testing, verify in Azure Portal:

- [ ] New app created with blank redirect URI initially
- [ ] "Allow public client flows" = Yes
- [ ] Only ONE redirect URI: `https://login.microsoftonline.com/common/oauth2/nativeclient`
- [ ] NO other redirect URIs (especially no localhost!)
- [ ] Platform = "Mobile and desktop applications"
- [ ] API permissions: Notes.Read + Notes.Read.All (with checkmarks)
- [ ] Account types = "Any tenant and personal accounts"
- [ ] New client ID copied to config.json
- [ ] Old client ID replaced in config.json
- [ ] No redirect_uri field in config.json
- [ ] Cache cleared (.cache* files deleted)

---

## Troubleshooting

### Still getting redirect errors?

**Wait 5 minutes** - Azure can take up to 5 minutes to fully propagate new app settings.

### "Access denied" error?

Make sure permissions are granted (green checkmarks in Azure Portal).

### "Invalid client" error?

Double-check client_id in config.json matches the Overview page in Azure.

### Device code not showing?

Check that MSAL library is installed:
```bash
python -c "import msal; print(msal.__version__)"
```

Should show version 1.x.x

---

## Summary: The Key Mistake

**The problem:** Your original app was created with redirect URIs configured from the start, making Azure treat it as a web/redirect-based application.

**The solution:** Create a NEW app with:
1. NO redirect URIs during creation
2. Public client flows enabled FIRST
3. Then add ONLY nativeclient URI
4. Never add localhost or any other URIs

This makes Azure properly recognize it as a device code flow application.

---

## After This Works

Once authentication succeeds, you'll be able to:
- ✅ Convert OneNote pages to PDF
- ✅ Handle wide pages without cutoff
- ✅ Preserve all formatting
- ✅ Batch convert entire sections
- ✅ Use both GUI and command line

The authentication only happens once - credentials are cached for future use!

---

**This WILL work. The key is creating the app correctly from the start!** 🚀
