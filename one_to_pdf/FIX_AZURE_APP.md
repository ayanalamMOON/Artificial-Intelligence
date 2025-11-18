# 🔧 FIX: "Client application must be marked as 'mobile'" Error

## The Problem

You're getting this error:
```
AADSTS70002: The provided client is not supported for this feature.
The client application must be marked as 'mobile.'
```

This means your Azure app registration needs to be configured as a **Mobile and Desktop Application**.

## Quick Fix (5 minutes)

### Step 1: Go to Azure Portal

1. Open: **https://portal.azure.com**
2. Sign in with your Microsoft account

### Step 2: Find Your App Registration

1. Search for **"Azure Active Directory"** or **"Microsoft Entra ID"**
2. Click **App registrations** in the left menu
3. Find and click on **"OneNote to PDF Converter"** (or whatever you named it)

### Step 3: Configure as Mobile/Desktop App

1. In the left menu, click **Authentication**

2. Look at the **Platform configurations** section

3. If you see **"Mobile and desktop applications"** already there:
   - Click on it to edit
   - Make sure these are checked:
     - ✅ `https://login.microsoftonline.com/common/oauth2/nativeclient`
     - ✅ `http://localhost`

4. If you DON'T see "Mobile and desktop applications":
   - Click **+ Add a platform**
   - Select **Mobile and desktop applications**
   - Check these boxes:
     - ✅ `https://login.microsoftonline.com/common/oauth2/nativeclient`
     - ✅ `http://localhost`
   - Click **Configure**

### Step 4: Enable Public Client Flow

This is CRITICAL:

1. Still on the **Authentication** page
2. Scroll down to **Advanced settings**
3. Find **"Allow public client flows"**
4. Set it to **Yes**
5. Click **Save** at the top

### Step 5: Verify Configuration

You should now see:

```
Platform configurations
├── Mobile and desktop applications
    ├── ✓ https://login.microsoftonline.com/common/oauth2/nativeclient
    └── ✓ http://localhost

Advanced settings
└── Allow public client flows: Yes
```

### Step 6: Test Again

Now try running the converter:

```bash
python gui_converter.py
```

It should work now! 🎉

## Visual Guide

### Where to Click:

```
Azure Portal
└── Azure Active Directory
    └── App registrations
        └── [Your App: OneNote to PDF Converter]
            └── Authentication (left menu) ←← CLICK HERE
                ├── Platform configurations
                │   └── + Add a platform ←← CLICK if needed
                │       └── Mobile and desktop applications ←← SELECT
                │           ├── ✓ https://login.microsoftonline.com/common/oauth2/nativeclient
                │           └── ✓ http://localhost
                │
                └── Advanced settings
                    └── Allow public client flows: Yes ←← SET TO YES
```

## What Changed?

**Before:** Azure thought your app was a web application
**After:** Azure knows your app is a desktop application

Desktop apps use **Device Code Flow** for authentication, which:
- Doesn't require a client secret (more secure!)
- Works on any device
- Lets you authenticate in a browser
- Is perfect for Python desktop apps

## Still Not Working?

If you still get errors after these changes:

1. **Wait 5 minutes** - Azure can take a few minutes to propagate changes
2. **Try clearing the cache** - Delete any `.cache` files in the one_to_pdf folder
3. **Check your client_id** - Make sure it's correct in config.json
4. **Verify permissions** - Make sure Notes.Read and Notes.Read.All are granted

## Alternative: Create a New App

If you're still stuck, it might be easier to create a fresh app registration:

1. Delete the old app registration in Azure Portal
2. Follow the updated AZURE_SETUP_GUIDE.md
3. When creating the app, choose **Mobile and desktop applications** from the start

## Quick Checklist

- [ ] Opened Azure Portal → Azure AD → App registrations
- [ ] Found my app registration
- [ ] Clicked Authentication
- [ ] Added "Mobile and desktop applications" platform
- [ ] Checked the two redirect URIs
- [ ] Set "Allow public client flows" to YES
- [ ] Clicked Save
- [ ] Waited 2-5 minutes for changes to propagate
- [ ] Tested with: `python gui_converter.py`

---

**Once this is fixed, authentication will work perfectly!** 🚀

The device code flow is actually better than web authentication because:
- No need to handle redirect URLs
- Works on any device
- More secure (no client secrets)
- Better for desktop applications
