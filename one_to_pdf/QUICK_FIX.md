# ⚡ QUICK FIX CARD - localhost 404 Error

## 🎯 THE PROBLEM
Azure is redirecting to localhost because `http://localhost` redirect URI is configured in your Azure app.

## ✅ THE SOLUTION (2 minutes)

### Go to Azure Portal:
1. https://portal.azure.com
2. Azure Active Directory → App registrations → [Your App]
3. Click "Authentication"

### Under "Mobile and desktop applications":
**UNCHECK** `http://localhost`
**KEEP ONLY** `https://login.microsoftonline.com/common/oauth2/nativeclient`

### In "Advanced settings":
**Set** "Allow public client flows" = **Yes**

### Click "Save"

### Wait 2 minutes, then:
```bash
python gui_converter.py
```

---

## 📋 Your Azure Config Should Look Like:

```
Authentication
├── Platform configurations
│   └── Mobile and desktop applications
│       └── ✓ https://login.microsoftonline.com/common/oauth2/nativeclient
│           (ONLY THIS ONE - no localhost!)
│
└── Advanced settings
    └── Allow public client flows: Yes
```

---

## ✨ What Happens After Fix:

```bash
$ python gui_converter.py

============================================================
MICROSOFT AUTHENTICATION REQUIRED
============================================================

1. Open your browser and go to: https://microsoft.com/devicelogin
2. Enter this code: ABC12-XYZ
...
```

1. **You** manually open microsoft.com/devicelogin in browser
2. **You** enter the code shown (ABC12-XYZ)
3. **You** sign in with Microsoft account
4. **You** close browser and return to terminal
5. **App** continues automatically

**NO localhost, NO redirect, NO 404!** ✅

---

## 🔍 Quick Check:
- [ ] Unchecked `http://localhost` in Azure
- [ ] Only `nativeclient` URI is checked
- [ ] "Allow public client flows" = Yes
- [ ] Clicked Save
- [ ] Waited 2-3 minutes
- [ ] Tested: `python gui_converter.py`

Done! 🚀
