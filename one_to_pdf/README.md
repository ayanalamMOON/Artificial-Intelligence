# OneNote to PDF Converter

A comprehensive tool that converts OneNote pages to PDF while preserving formatting and handling wide content that typically gets cut off in other converters.

## Features

- ✅ Preserves original OneNote formatting
- ✅ Handles wide pages without cutting off content
- ✅ Maintains images, tables, and complex layouts
- ✅ Supports batch conversion
- ✅ Configurable page sizes and margins
- ✅ Uses Python + Node.js hybrid approach for optimal OneNote formatting
- ✅ Intelligent fallback system ensures reliability

## Architecture

- **Python Backend**: Handles OneNote API interaction, data extraction, and PDF generation
- **Node.js Puppeteer (Primary)**: Handles complex OneNote formatting with superior rendering
- **Python Playwright (Fallback)**: Backup renderer if Node.js is unavailable
- **Hybrid Approach**: Combines strengths of both technologies for optimal results

## Requirements

### Python Dependencies (Required)
```bash
pip install -r requirements.txt
# Includes Playwright for HTML rendering
```

### Node.js Dependencies (Recommended for Complex Formatting)
Node.js Puppeteer provides superior handling of complex OneNote formatting.
```bash
npm install  # Recommended for best results
```
Python Playwright will be used as fallback if Node.js is unavailable.

## Installation

### Quick Setup (Recommended)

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

### Manual Setup

1. Create virtual environment at project root:
   ```bash
   cd "Artificial Intelligence"
   python -m venv .venv
   source .venv/Scripts/activate  # Windows Git Bash
   ```

2. Install Python dependencies:
   ```bash
   cd one_to_pdf
   pip install -r requirements.txt
   ```

3. Install Node.js dependencies:
   ```bash
   npm install
   ```

4. Install Playwright browsers:
   ```bash
   playwright install chromium
   ```

See `QUICKSTART.md` for a quick reference or `SETUP_GUIDE.md` for detailed instructions.

## Usage

### Command Line Interface

```bash
# Convert a single OneNote page
python converter.py --notebook "My Notebook" --section "My Section" --page "My Page" --output output.pdf

# Convert all pages in a section
python converter.py --notebook "My Notebook" --section "My Section" --output-dir ./pdfs

# Use custom page width for wide content
python converter.py --notebook "My Notebook" --section "My Section" --page "My Page" --width 2000 --output wide_page.pdf
```

### GUI Interface

```bash
python gui_converter.py
```

## Configuration

Edit `config.json` to set default options:

```json
{
  "default_width": 1600,
  "default_height": 2400,
  "preserve_aspect_ratio": true,
  "quality": "high",
  "margin": 20
}
```

## How It Works

1. **Extract**: Python connects to OneNote API and extracts page content as HTML
2. **Render**: JavaScript renders the HTML with proper styling and layout
3. **Capture**: JavaScript captures the rendered content as high-quality images
4. **Convert**: Python assembles images into a PDF with proper page sizing

## Advantages Over Online Converters

- **No Content Cutoff**: Automatically adjusts page width to accommodate wide content
- **Format Preservation**: Maintains original fonts, colors, and layouts
- **Privacy**: All processing happens locally, no cloud uploads
- **Batch Processing**: Convert multiple pages efficiently
- **Customization**: Full control over output settings
- **Intelligent Fallback**: Node.js for complex formatting, Python as backup
- **Reliable**: Dual rendering engines ensure conversion always succeeds

## Troubleshooting

### Authentication Issues
Make sure you're signed in to your Microsoft account and have granted the necessary permissions.

### Wide Pages Still Cut Off
Increase the `--width` parameter or set `auto_detect_width: true` in config.

### Missing Formatting
Ensure all required fonts are installed on your system.

## License

MIT License
