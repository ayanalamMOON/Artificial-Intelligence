# 🚨 CRITICAL FIX: localhost 404 Error During Authentication

## The Error You're Seeing

```
This localhost page can't be found
http://localhost/?error=invalid_request&error_description=The%20provided%20request%20must%20include%20a%20'response_type'%20input%20parameter.
HTTP ERROR 404
```

## What This Means

Azure is trying to use **Web Authentication (OAuth redirect flow)** instead of **Device Code Flow**. This happens when your Azure app has redirect URIs configured incorrectly.

## ✅ THE FIX (Do This Now - 3 minutes)

### Option 1: Use Only Native Client URI (Recommended)

1. **Go to Azure Portal**: https://portal.azure.com

2. **Navigate to**: Azure Active Directory → App registrations → [Your App]

3. **Click**: "Authentication" in left menu

4. **Under "Platform configurations"**, find "Mobile and desktop applications"

5. **UNCHECK** `http://localhost` (leave it unchecked!)

6. **KEEP CHECKED**: Only this one:
   - ✅ `https://login.microsoftonline.com/common/oauth2/nativeclient`

7. **Scroll down** to "Advanced settings"

8. **Verify**: "Allow public client flows" is **Yes**

9. **Click**: "Save"

10. **Wait 2 minutes**, then test: `python gui_converter.py`

---

### Option 2: Start Fresh with Correct Settings

If Option 1 doesn't work, create a NEW app with correct settings:

#### Step 1: Delete Current App
1. Azure Portal → Azure Active Directory → App registrations
2. Click your app
3. Click "Delete" → Confirm

#### Step 2: Create New App (The RIGHT Way)

1. Click **+ New registration**

2. Fill in:
   - **Name**: `OneNote PDF Converter`
   - **Account types**: "Accounts in any organizational directory and personal Microsoft accounts"
   - **Redirect URI**: **SKIP THIS - Leave blank!**

3. Click **Register**

#### Step 3: Configure Authentication

1. In the newly created app, click **Authentication** (left menu)

2. Click **+ Add a platform**

3. Select **Mobile and desktop applications**

4. **CHECK ONLY**:
   - ✅ `https://login.microsoftonline.com/common/oauth2/nativeclient`
   - ⬜ `http://localhost` ← **UNCHECK THIS!**
   - ⬜ All other options ← **UNCHECK THESE TOO!**

5. Click **Configure**

6. Scroll to **Advanced settings**

7. Set **"Allow public client flows"** to **Yes**

8. Click **Save**

#### Step 4: Add API Permissions

1. Click **API permissions** (left menu)
2. Click **+ Add a permission**
3. Select **Microsoft Graph**
4. Select **Delegated permissions**
5. Search "Notes" and add:
   - ✅ Notes.Read
   - ✅ Notes.Read.All
6. Click **Add permissions**
7. Click **Grant admin consent** (if shown)

#### Step 5: Get New Client ID

1. Click **Overview**
2. Copy **Application (client) ID**
3. Update `config.json`:

```json
{
  "onenote": {
    "client_id": "YOUR_NEW_CLIENT_ID_HERE",
    "client_secret": "",
    "tenant_id": "common",
    "scopes": ["Notes.Read", "Notes.Read.All"]
  }
}
```

**REMOVE** the `"redirect_uri"` line if present!

#### Step 6: Test

```bash
python gui_converter.py
```

---

## Why This Happens

### ❌ WRONG Configuration:
```
Mobile and desktop applications
├── ✓ https://login.microsoftonline.com/common/oauth2/nativeclient
└── ✓ http://localhost  ← THIS CAUSES THE PROBLEM!
```

When `http://localhost` is checked, Azure thinks you want web/redirect authentication, so it tries to redirect your browser to localhost after authentication.

### ✅ CORRECT Configuration:
```
Mobile and desktop applications
└── ✓ https://login.microsoftonline.com/common/oauth2/nativeclient ONLY!

Advanced settings
└── Allow public client flows: Yes
```

---

## What Should Happen (After Fix)

When you run `python gui_converter.py` with correct settings:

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
1. You manually open https://microsoft.com/devicelogin
2. Enter the code (ABC12-XYZ)
3. Sign in
4. **NO REDIRECT** - just return to terminal
5. App continues automatically

**You should NEVER see localhost:// in your browser!**

---

## Quick Diagnostic

Check your Azure configuration right now:

1. Go to Azure Portal → Your App → Authentication
2. Look under "Mobile and desktop applications"
3. **If you see `http://localhost` checked** → That's the problem!
4. **Uncheck it**, keep only nativeclient URI
5. Save and wait 2 minutes
6. Try again

---

## Common Mistakes

| ❌ Wrong                                 | ✅ Right                           |
| --------------------------------------- | --------------------------------- |
| Both nativeclient AND localhost checked | Only nativeclient checked         |
| Using Web platform                      | Using Mobile and desktop platform |
| "Allow public client flows" = No        | "Allow public client flows" = Yes |
| Application permissions                 | Delegated permissions             |

---

## Still Getting localhost Error?

### Clear Browser Cache
The error might be cached in your browser:
1. Close ALL browser windows
2. Open a NEW private/incognito window
3. Try authentication again

### Clear MSAL Cache
```bash
cd one_to_pdf
# Windows
del .cache* 2>nul
# Linux/Mac
rm -f .cache*
```

### Verify Config
Check `config.json` doesn't have `redirect_uri`:

```json
{
  "onenote": {
    "client_id": "your-client-id",
    "tenant_id": "common",
    "scopes": ["Notes.Read", "Notes.Read.All"]
    // NO "redirect_uri" here!
  }
}
```

---

## The Bottom Line

**Device Code Flow** = No localhost, no redirect
- User manually goes to microsoft.com/devicelogin
- Enters a code
- Closes browser
- App continues

**Web Flow** = Uses localhost redirect (not what we want!)
- Browser automatically redirects to localhost
- Requires a web server running
- Causes 404 errors

We want **Device Code Flow**! That's why we must:
1. Use ONLY nativeclient redirect URI in Azure
2. NOT use http://localhost
3. Set "Allow public client flows" to Yes

---

## After You Fix This

Once configured correctly, authentication takes 30 seconds:
1. Run script
2. See device code
3. Go to microsoft.com/devicelogin
4. Enter code
5. Sign in
6. Close browser
7. Done! ✅

No localhost, no errors, no redirects. Simple and secure! 🚀
