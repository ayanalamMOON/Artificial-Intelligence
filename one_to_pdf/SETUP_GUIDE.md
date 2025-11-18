# Setup Guide for OneNote to PDF Converter

## Prerequisites

1. **Python 3.8+** installed
2. **Node.js 16+** installed
3. **Microsoft Azure Account** (for OneNote API access)

## Step 1: Azure App Registration

To access OneNote via Microsoft Graph API, you need to register an application:

1. Go to [Azure Portal](https://portal.azure.com)
2. Navigate to **Azure Active Directory** > **App registrations**
3. Click **New registration**
4. Fill in:
   - **Name**: OneNote to PDF Converter
   - **Supported account types**: Personal Microsoft accounts only
   - **Redirect URI**: Leave blank for now
5. Click **Register**

6. After registration, note down:
   - **Application (client) ID**
   - **Directory (tenant) ID**

7. Go to **API permissions**:
   - Click **Add a permission**
   - Select **Microsoft Graph**
   - Choose **Delegated permissions**
   - Add: `Notes.Read`, `Notes.Read.All`
   - Click **Add permissions**
   - Click **Grant admin consent**

8. (Optional) If you need a client secret:
   - Go to **Certificates & secrets**
   - Click **New client secret**
   - Add description and expiry
   - **Copy the secret value immediately** (you won't see it again)

## Step 2: Install Dependencies

### Automated Setup (Recommended)

**For Windows (PowerShell/CMD):**
```bash
cd one_to_pdf
setup.bat
```

**For Linux/Mac/Git Bash:**
```bash
cd one_to_pdf
chmod +x setup.sh
./setup.sh
```

This script will:
1. Create a virtual environment at `../.venv`
2. Activate the virtual environment
3. Upgrade pip
4. Install all Python dependencies
5. Install Node.js dependencies

### Manual Setup

If you prefer to install manually:

**1. Create and activate virtual environment:**

```bash
# Navigate to project root
cd "Artificial Intelligence"

# Create virtual environment
python -m venv .venv

# Activate on Windows (Git Bash):
source .venv/Scripts/activate

# Activate on Linux/Mac:
source .venv/bin/activate
```

**2. Install Python dependencies:**

```bash
cd one_to_pdf

# Make sure virtual environment is activated (you should see (.venv) in prompt)
pip install -r requirements.txt
```

**3. Install Node.js dependencies:**

```bash
npm install
```

**4. Install Playwright browsers:**

```bash
playwright install chromium
```

### Setup with UV (Fastest Option)

If you have [UV](https://github.com/astral-sh/uv) installed (10-100x faster than pip):

```bash
cd "Artificial Intelligence"

# Create virtual environment with uv
uv venv .venv

# Activate it
source .venv/Scripts/activate  # Windows Git Bash
# source .venv/bin/activate    # Linux/Mac

# Install dependencies with uv
cd one_to_pdf
uv pip install -r requirements.txt

# Install Node.js dependencies
npm install

# Install Playwright
playwright install chromium
```

See `SETUP_UV.md` for more details on using UV.

## Step 3: Configuration

1. Copy the example configuration:
```bash
cp .env.example .env
```

2. Edit `config.json` with your Azure credentials:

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

Replace `YOUR_CLIENT_ID_HERE` with your Application (client) ID from Azure.

## Step 4: Test Installation

### Test Node.js Renderer

```bash
node renderer.js test.html test.png 1600 2
```

### Test Python Converter

```bash
python converter.py --help
```

### Test GUI

```bash
python gui_converter.py
```

## Step 5: First Conversion

### Using Command Line

```bash
python converter.py \
  --notebook "Personal" \
  --section "Notes" \
  --page "Meeting Notes" \
  --output meeting_notes.pdf
```

### Using GUI

1. Run: `python gui_converter.py`
2. Click "Authenticate with Microsoft"
3. Follow the device code flow (open browser, enter code)
4. Select your notebook, section, and page
5. Click "Convert to PDF"

## Common Issues

### Issue: "Module not found" errors

**Solution**: Make sure you're in the correct directory and have activated your virtual environment:

```bash
# Navigate to project root first
cd "Artificial Intelligence"

# Create virtual environment at root level
python -m venv .venv

# Activate on Windows Git Bash:
source .venv/Scripts/activate

# Activate on Linux/Mac:
# source .venv/bin/activate

# Navigate to one_to_pdf and install
cd one_to_pdf
pip install -r requirements.txt
```

### Issue: "ERROR: Could not find an activated virtualenv (required)"

**Solution**: You used the wrong pip command. The correct command is:

```bash
# WRONG: pip install -t requirements.txt
# CORRECT:
pip install -r requirements.txt
```

The `-r` flag means "install from requirements file", not `-t` (which is for target directory).

Also ensure virtual environment is activated (you should see `(.venv)` or `(artificial-intelligence)` in your prompt).

### Issue: "Node command not found"

**Solution**: Install Node.js from [nodejs.org](https://nodejs.org)

### Issue: Authentication fails

**Solution**:
1. Check your `client_id` in config.json
2. Make sure API permissions are granted in Azure Portal
3. Try signing out and back in to your Microsoft account

### Issue: "Puppeteer cannot find Chrome"

**Solution**: Install Chromium for Puppeteer:

```bash
npm install puppeteer
# Or manually install Chromium
playwright install chromium
```

### Issue: Wide content still gets cut off

**Solution**:
1. Set `"auto_detect_width": true` in config.json
2. Or manually specify width: `--width 2500`
3. Check the rendered HTML in temp directory to debug

### Issue: PDF is blank or missing content

**Solution**:
1. Check that Node.js renderer is working: `node renderer.js test.html test.png`
2. Increase timeout in renderer.js
3. Check for JavaScript errors in the console

## Advanced Configuration

### Custom Page Sizes

Edit `config.json`:

```json
{
  "rendering": {
    "default_width": 2000,
    "default_height": 3000,
    "max_width": 4000
  }
}
```

### High-DPI Output

Increase scale factor for better quality:

```json
{
  "rendering": {
    "scale_factor": 3
  }
}
```

### Batch Processing

Create a script to convert multiple pages:

```python
from converter import OneNoteToPDFConverter

converter = OneNoteToPDFConverter()
pages = [
    ("Notebook1", "Section1", "Page1", "output1.pdf"),
    ("Notebook1", "Section1", "Page2", "output2.pdf"),
]

for notebook, section, page, output in pages:
    converter.convert_page(notebook, section, page, output)
```

## Performance Tips

1. **Enable caching**: Set `"use_cache": true` in config.json
2. **Parallel processing**: Set `"parallel_processing": true`
3. **Reduce scale factor**: Use `2` instead of `3` for faster rendering
4. **Use batch conversion**: Convert entire sections at once

## Security Notes

- Never commit `config.json` or `.env` with real credentials
- Keep your client secret secure
- Use environment variables for production deployments
- Consider using Azure Key Vault for storing secrets

## Getting Help

If you encounter issues:

1. Check the log output for error messages
2. Review the SETUP_GUIDE.md (this file)
3. Check if Node.js and Python are properly installed
4. Verify Azure app permissions
5. Test with a simple notebook page first

## Next Steps

Once setup is complete:

1. Try converting different types of content (images, tables, code)
2. Experiment with different page widths
3. Create custom templates or styles
4. Integrate with your workflow or automation

Enjoy your OneNote to PDF conversions!
