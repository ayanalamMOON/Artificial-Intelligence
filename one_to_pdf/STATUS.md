# ✅ Installation Complete!

## Status: Ready to Use

All dependencies have been successfully installed:

### ✅ Python Packages (39 installed)
- requests, beautifulsoup4, lxml
- Pillow, reportlab, PyPDF2
- msal, O365
- playwright, selenium
- python-dotenv, colorama, tqdm
- and more...

### ✅ Playwright Browsers
- Chromium browser installed and ready

### ✅ Node.js Packages (157 installed)
- puppeteer (for HTML rendering)
- jsdom (for DOM manipulation)

## 🚀 How to Use

### Option 1: GUI (Easiest)

```bash
cd one_to_pdf
python gui_converter.py
```

### Option 2: Command Line

```bash
cd one_to_pdf

# Convert a single page
python converter.py \
  --notebook "My Notebook" \
  --section "My Section" \
  --page "My Page" \
  --output output.pdf

# Convert with custom width (for wide content)
python converter.py \
  --notebook "My Notebook" \
  --section "My Section" \
  --page "My Page" \
  --width 2500 \
  --output wide_page.pdf

# Convert entire section
python converter.py \
  --notebook "My Notebook" \
  --section "My Section" \
  --output-dir ./pdfs
```

## ⚙️ Configuration Required

Before first use, you need to set up Azure credentials:

1. Go to [Azure Portal](https://portal.azure.com)
2. Register an application
3. Get your Client ID and Tenant ID
4. Add API permissions: `Notes.Read`, `Notes.Read.All`
5. Update `config.json`:

```json
{
  "onenote": {
    "client_id": "YOUR_CLIENT_ID_HERE",
    "client_secret": "YOUR_CLIENT_SECRET_HERE",
    "tenant_id": "common",
    "scopes": ["Notes.Read", "Notes.Read.All"]
  }
}
```

See `SETUP_GUIDE.md` for detailed Azure setup instructions.

## 📝 Key Features

✨ **No Content Cutoff** - Auto-detects and accommodates wide content
✨ **Format Preservation** - Maintains all OneNote formatting
✨ **Batch Processing** - Convert entire sections
✨ **Local Processing** - Privacy-friendly, no cloud uploads
✨ **High Quality** - 2x scale factor for sharp PDFs

## 🔧 Quick Commands

### Activate Virtual Environment:
```bash
# Always activate before using
source .venv/Scripts/activate  # Windows Git Bash
# source .venv/bin/activate    # Linux/Mac
```

### Test Installation:
```bash
cd one_to_pdf
python converter.py --help
python gui_converter.py  # Should open GUI
```

### Re-install if Needed:
```bash
cd one_to_pdf
./install_all.sh    # Complete reinstall
```

## 📚 Documentation

- **README.md** - Overview and features
- **QUICKSTART.md** - Command reference
- **SETUP_GUIDE.md** - Detailed setup (Azure, etc.)
- **SETUP_UV.md** - UV package manager guide

## 💡 Tips

1. **Wide Content**: Use `--width 2500` or enable `auto_detect_width` in config.json
2. **Better Quality**: Increase `scale_factor` to 3 in config.json
3. **Faster Installs**: Use `uv` instead of `pip` for 10-100x speed
4. **Batch Convert**: Omit `--page` to convert entire section

## ⚠️ Important Notes

- Virtual environment must be activated to use the converter
- Azure credentials are required for first run
- Node.js is used for accurate HTML rendering
- Playwright uses Chromium for rendering

## 🎉 You're All Set!

Just configure your Azure credentials and you're ready to convert OneNote pages to PDF!

Need help? Check the documentation files or see the examples in SETUP_GUIDE.md.
