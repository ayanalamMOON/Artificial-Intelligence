# Quick Reference - OneNote to PDF Converter

## Installation Commands

### Using the automated setup script:

**Windows:**
```bash
cd one_to_pdf
setup.bat
```

**Linux/Mac/Git Bash:**
```bash
cd one_to_pdf
chmod +x setup.sh
./setup.sh
```

### Manual installation:

```bash
# 1. Navigate to project root
cd "Artificial Intelligence"

# 2. Create virtual environment
python -m venv .venv

# 3. Activate virtual environment
source .venv/Scripts/activate    # Windows Git Bash
# source .venv/bin/activate      # Linux/Mac

# 4. Install Python dependencies
cd one_to_pdf
pip install -r requirements.txt

# 5. Install Node.js dependencies
npm install

# 6. Install Playwright browsers
playwright install chromium
```

### With UV (fastest):

```bash
cd "Artificial Intelligence"
uv venv .venv
source .venv/Scripts/activate    # Windows Git Bash
cd one_to_pdf
uv pip install -r requirements.txt
npm install
playwright install chromium
```

## Running the Application

### GUI Mode:

**Windows:**
```bash
cd one_to_pdf
run_gui.bat
```

**Linux/Mac/Git Bash:**
```bash
cd one_to_pdf
chmod +x run_gui.sh
./run_gui.sh
```

**Manual:**
```bash
source ../.venv/Scripts/activate  # or .venv/bin/activate
python gui_converter.py
```

### Command Line:

```bash
# Make sure virtual environment is activated
source ../.venv/Scripts/activate

# Convert single page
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
  --output wide_output.pdf

# Convert entire section
python converter.py \
  --notebook "My Notebook" \
  --section "My Section" \
  --output-dir ./my_pdfs
```

## Common Issues

### Wrong pip command:
```bash
# ❌ WRONG:
pip install -t requirements.txt

# ✅ CORRECT:
pip install -r requirements.txt
```

### Virtual environment not activated:
```bash
# You should see (.venv) in your prompt like:
# (.venv) ayana@AyansTuf MINGW64 ~/Projects/Stats&AI/Artificial Intelligence

# If not, activate it:
source .venv/Scripts/activate    # Windows Git Bash
# source .venv/bin/activate      # Linux/Mac
```

### Can't find python:
```bash
# Make sure you're using the venv python:
which python
# Should show: /c/Users/ayana/Projects/Stats&AI/Artificial Intelligence/.venv/Scripts/python

# If not, activate the virtual environment first
```

## Configuration

Edit `config.json` to change default settings:

```json
{
  "rendering": {
    "default_width": 1600,
    "auto_detect_width": true,
    "max_width": 3000,
    "scale_factor": 2
  }
}
```

## File Structure

```
Artificial Intelligence/
├── .venv/                      # Virtual environment (created during setup)
└── one_to_pdf/
    ├── converter.py            # Main Python converter
    ├── renderer.js             # JavaScript renderer
    ├── gui_converter.py        # GUI application
    ├── config.json             # Configuration
    ├── requirements.txt        # Python dependencies
    ├── package.json            # Node.js dependencies
    ├── setup.bat               # Windows setup script
    ├── setup.sh                # Linux/Mac setup script
    ├── run_gui.bat             # Windows GUI launcher
    └── run_gui.sh              # Linux/Mac GUI launcher
```

## Azure Setup (First Time Only)

1. Go to [Azure Portal](https://portal.azure.com)
2. Create App Registration
3. Get Client ID and Tenant ID
4. Add API permissions: `Notes.Read`, `Notes.Read.All`
5. Update `config.json` with your credentials

See `SETUP_GUIDE.md` for detailed Azure setup instructions.
