# How to Get Azure Credentials for OneNote API

## Overview
To access OneNote through Microsoft Graph API, you need to register an application in Azure and get credentials. This is FREE and takes about 5-10 minutes.

## Step-by-Step Guide

### Step 1: Access Azure Portal

1. Go to **https://portal.azure.com**
2. Sign in with your Microsoft account (the same one you use for OneNote)
3. If you don't have an Azure account, you can create a FREE one - no credit card required for this feature

### Step 2: Register a New Application

1. In the Azure Portal, search for **"Azure Active Directory"** or **"Microsoft Entra ID"** in the top search bar
2. Click on **Azure Active Directory** (or Microsoft Entra ID)
3. In the left menu, click on **App registrations**
4. Click **+ New registration** button at the top

### Step 3: Configure Your Application

Fill in the registration form:

**Name:**
```
OneNote to PDF Converter
```

**Supported account types:** Select one of these:
- ✅ **"Accounts in any organizational directory and personal Microsoft accounts"** (Recommended)
  - Choose this if you use a personal Microsoft account
- Or **"Personal Microsoft accounts only"**
  - If you only have a personal account

**Redirect URI:**
- Platform: Select **"Mobile and desktop applications"**
- Redirect URI: Enter **`http://localhost`**

Click **Register** button

### Step 4: Configure as Mobile/Desktop App (CRITICAL!)

This step is essential for device code flow authentication:

1. After registration, in the left menu, click **Authentication**
2. Under **Platform configurations**, you should see **Mobile and desktop applications**
3. If you don't see it, click **+ Add a platform**
4. Select **Mobile and desktop applications**
5. Check the box for: **✅ https://login.microsoftonline.com/common/oauth2/nativeclient**
6. Also check: **✅ http://localhost**
7. Scroll down to **Advanced settings** section
8. Under **Allow public client flows**, set to **Yes**
9. Click **Save** at the top

**This is CRITICAL:** Without marking the app as "mobile and desktop", device code authentication will fail!

### Step 5: Get Your Client ID

After registration, you'll see the **Overview** page:

1. Find **Application (client) ID** - it looks like:
   ```
   12345678-1234-1234-1234-123456789abc
   ```
2. **COPY THIS** - this is your `client_id`

3. Also note the **Directory (tenant) ID** (optional, but good to have)

### Step 6: Configure API Permissions

This is CRITICAL - without these permissions, you can't access OneNote:

1. In the left menu, click **API permissions**
2. Click **+ Add a permission**
3. Select **Microsoft Graph**
4. Select **Delegated permissions** (NOT Application permissions)
5. In the search box, type **"Notes"**
6. Check these boxes:
   - ✅ **Notes.Read** - Read user OneNote notebooks
   - ✅ **Notes.Read.All** - Read all OneNote notebooks that user can access
7. Click **Add permissions** button

### Step 7: Grant Admin Consent (If Required)

If you see a warning about admin consent:
1. Click **Grant admin consent for [your account]**
2. Click **Yes** to confirm

You should see green checkmarks next to your permissions.

### Step 8: Update config.json

Now open `config.json` in the `one_to_pdf` folder and update it:

```json
{
  "onenote": {
    "client_id": "PASTE_YOUR_CLIENT_ID_HERE",
    "client_secret": "",
    "tenant_id": "common",
    "scopes": ["Notes.Read", "Notes.Read.All"]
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

Replace `PASTE_YOUR_CLIENT_ID_HERE` with the actual Client ID you copied in Step 4.

### Step 9: Test Your Configuration

Run the converter for the first time:

```bash
cd one_to_pdf
python gui_converter.py
```

Or try the CLI:

```bash
python converter.py --notebook "Personal" --section "Quick Notes" --page "Test" --output test.pdf
```

**First Run Authentication:**
- You'll see a device code message like: "To sign in, use a web browser to open https://microsoft.com/devicelogin and enter the code ABC123XYZ"
- Open your browser and go to that URL
- Enter the code shown
- Sign in with your Microsoft account
- Grant permissions when asked
- Return to the application - it will continue automatically

After the first authentication, credentials are cached, so you won't need to do this again.

## Visual Guide

### Where to Find Things in Azure Portal:

```
Azure Portal (portal.azure.com)
  └── Azure Active Directory (or Microsoft Entra ID)
      └── App registrations
          └── + New registration
              ├── Name: OneNote to PDF Converter
              ├── Account types: Personal accounts
              └── Register →
                  ├── Overview → Application (client) ID ✓
                  └── API permissions →
                      └── Add permission →
                          └── Microsoft Graph →
                              └── Delegated permissions →
                                  ├── Notes.Read ✓
                                  └── Notes.Read.All ✓
```

## Troubleshooting

### "Invalid client" error
- Double-check your `client_id` in config.json
- Make sure there are no extra spaces or quotes

### "Insufficient permissions" error
- Make sure you added **Notes.Read** and **Notes.Read.All**
- Make sure you selected **Delegated permissions** (not Application)
- Try granting admin consent

### "AADSTS700016: Application not found" error
- Make sure you're signing in with the same Microsoft account
- Check that tenant_id is set to "common" in config.json

### Authentication window doesn't open
- The device code flow doesn't open a window automatically
- Manually open https://microsoft.com/devicelogin
- Enter the code shown in your terminal

## Security Notes

- Your `client_id` is safe to share (it's public)
- Don't create a `client_secret` unless specifically needed
- The device code flow is the most secure for desktop apps
- Your credentials are stored locally only
- No passwords are stored in config.json

## Quick Checklist

- [ ] Signed in to https://portal.azure.com
- [ ] Created app registration
- [ ] Copied Application (client) ID
- [ ] Added Notes.Read and Notes.Read.All permissions
- [ ] Granted admin consent (if required)
- [ ] Updated config.json with client_id
- [ ] Tested authentication with GUI or CLI

## Need Help?

If you're stuck:
1. Check the Azure Portal screenshots in this guide
2. Make sure you're signed in with your Microsoft account
3. Verify API permissions are granted (green checkmarks)
4. Try the test authentication with: `python gui_converter.py`

## What's Next?

Once configured, you can:
- Convert single OneNote pages to PDF
- Batch convert entire sections
- Handle wide pages without cutoff
- Preserve all formatting and images

```bash
# Convert your first page
python converter.py --notebook "Personal" --section "Notes" --page "My Page" --output my_page.pdf
```

Enjoy your OneNote to PDF converter! 🎉
