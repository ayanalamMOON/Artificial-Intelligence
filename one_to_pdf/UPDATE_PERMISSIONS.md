# 🔄 UPDATE: New Permissions Required

## What Changed

The converter now has enhanced features:
1. ✅ **Shows authenticated user** - displays which account you're using
2. ✅ **Tries multiple API endpoints** - automatically falls back if one fails
3. ✅ **OneDrive support** - can access OneNote files stored in OneDrive

## New Permissions Needed

To enable OneDrive access, you need to add these permissions in Azure:

### Quick Steps (3 minutes):

1. **Go to Azure Portal**: https://portal.azure.com

2. **Navigate to**: Azure Active Directory → App registrations → [Your App]

3. **Click**: "API permissions" (left menu)

4. **Click**: "+ Add a permission"

5. **Select**: "Microsoft Graph"

6. **Select**: "Delegated permissions"

7. **Search and add** these (if not already present):
   - ✅ **Files.Read** - Read user files
   - ✅ **Files.Read.All** - Read all files user can access
   - ✅ **User.Read** - Read user profile

8. **Click**: "Add permissions"

9. **Click**: "Grant admin consent for [account]" (if available)

10. **Wait**: 2-3 minutes for changes to propagate

### Verify Your Permissions

Your API permissions should now include:

```
Microsoft Graph (5 permissions)
├── Files.Read                    ✓ Granted
├── Files.Read.All                ✓ Granted
├── Notes.Read                    ✓ Granted
├── Notes.Read.All                ✓ Granted
└── User.Read                     ✓ Granted
```

## Clear Cache and Re-authenticate

After adding permissions:

```bash
# Clear authentication cache
rm .cache* 2>/dev/null || del .cache*

# Run converter - you'll need to authenticate again
python gui_converter.py
```

## What You'll See Now

When you run the converter:

```
Starting authentication...

============================================================
MICROSOFT AUTHENTICATION REQUIRED
============================================================
[... device code instructions ...]

✓ Authenticated as: Your Name
  Email: your.email@example.com

✓ Authentication successful!

Trying endpoint: Standard OneNote API
✓ Found 3 notebook(s)
```

The converter will automatically:
1. Show you which account is authenticated
2. Try v1.0 API first
3. Fall back to beta API if needed
4. Try OneDrive locations if OneNote API fails
5. Give helpful error messages if nothing works

## Benefits

### Multiple Endpoints
If one API endpoint is down or doesn't work for your account type, it automatically tries others.

### OneDrive Support
Some OneNote installations store notebooks in OneDrive. Now we can access those too!

### Better Diagnostics
You'll immediately see which account you're authenticated as, avoiding confusion.

## Troubleshooting

### "Insufficient privileges" error
- Make sure you added the new permissions
- Grant admin consent
- Wait 2-3 minutes
- Clear cache and re-authenticate

### Still getting 404
Even with all endpoints, if you get 404:
1. Open https://www.onenote.com
2. Sign in with the SAME account shown in authentication
3. Create a test notebook
4. Wait 2-3 minutes
5. Try again

### Wrong account showing
If the converter shows a different account than expected:
```bash
# Clear cache
rm .cache* 2>/dev/null || del .cache*

# Run again and authenticate with correct account
python gui_converter.py
```

## Ready to Test!

After adding permissions and clearing cache:

```bash
python gui_converter.py
```

You should see much better feedback about what's happening! 🚀
