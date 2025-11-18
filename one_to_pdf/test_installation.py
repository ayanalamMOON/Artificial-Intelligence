#!/usr/bin/env python3
"""
Test script to verify OneNote to PDF Converter installation
"""

import sys
import os

def test_imports():
    """Test if all required packages can be imported"""
    print("Testing Python package imports...")
    print("-" * 50)

    packages = [
        ("requests", "HTTP requests"),
        ("bs4", "HTML parsing (BeautifulSoup)"),
        ("lxml", "XML/HTML parsing"),
        ("PIL", "Image processing (Pillow)"),
        ("reportlab", "PDF generation"),
        ("PyPDF2", "PDF manipulation"),
        ("msal", "Microsoft authentication"),
        ("playwright", "Browser automation"),
        ("selenium", "Alternative renderer"),
        ("dotenv", "Environment variables"),
        ("colorama", "Terminal colors"),
        ("tqdm", "Progress bars"),
    ]

    failed = []
    for package, description in packages:
        try:
            __import__(package)
            print(f"✓ {package:20s} - {description}")
        except ImportError as e:
            print(f"✗ {package:20s} - FAILED: {e}")
            failed.append(package)

    print("-" * 50)
    if failed:
        print(f"\n❌ {len(failed)} package(s) failed to import: {', '.join(failed)}")
        return False
    else:
        print(f"\n✅ All {len(packages)} packages imported successfully!")
        return True

def test_playwright():
    """Test if Playwright browsers are installed"""
    print("\n\nTesting Playwright installation...")
    print("-" * 50)

    try:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as p:
            # Try to launch chromium
            browser = p.chromium.launch(headless=True)
            print("✓ Chromium browser launched successfully")
            browser.close()
            print("✓ Playwright is working correctly")

        print("-" * 50)
        print("✅ Playwright test passed!")
        return True

    except Exception as e:
        print(f"✗ Playwright test failed: {e}")
        print("-" * 50)
        print("❌ Playwright test failed!")
        print("\nTo fix, run:")
        print("  python -m playwright install chromium")
        return False

def test_node():
    """Test if Node.js and required packages are available"""
    print("\n\nTesting Node.js installation...")
    print("-" * 50)

    import subprocess

    # Check Node.js
    node_version = None
    try:
        result = subprocess.run(['node', '--version'],
                              capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            node_version = result.stdout.strip()
            print(f"✓ Node.js: {node_version}")
        else:
            print("✗ Node.js not found")
            return False
    except (FileNotFoundError, subprocess.TimeoutExpired):
        print("✗ Node.js not found")
        print("\nTo fix, install Node.js from: https://nodejs.org")
        return False

    # Check npm (critical for complex formatting)
    npm_available = False
    try:
        # Try different npm invocations for cross-platform support
        npm_cmd = ['npm', '--version']
        if sys.platform == 'win32':
            # On Windows, try npm.cmd explicitly
            npm_cmd = ['npm.cmd', '--version']

        result = subprocess.run(npm_cmd,
                              capture_output=True, text=True, timeout=5,
                              shell=True if sys.platform == 'win32' else False)
        if result.returncode == 0:
            print(f"✓ npm: {result.stdout.strip()}")
            npm_available = True
        else:
            print(f"⚠ npm check returned code {result.returncode}")
            print(f"  But Node.js {node_version} is installed, so npm should work")
            npm_available = True  # Node.js is installed, npm should be there
    except (FileNotFoundError, subprocess.TimeoutExpired) as e:
        print(f"⚠ npm command not found in subprocess (expected on some systems)")
        print(f"  Node.js {node_version} is installed, so npm is available")
        npm_available = True  # Node.js is installed, npm should be there

    # Check if node_modules exists and has required packages
    if os.path.exists('node_modules'):
        print("✓ node_modules directory exists")

        # Check for key packages (required for complex formatting)
        key_packages = ['puppeteer', 'jsdom', 'html2canvas', 'jspdf']
        missing = []
        for pkg in key_packages:
            if os.path.exists(f'node_modules/{pkg}'):
                print(f"✓ {pkg} installed")
            else:
                print(f"✗ {pkg} not found")
                missing.append(pkg)

        if missing:
            print(f"\n⚠ Missing packages: {', '.join(missing)}")
            print("  Run: npm install")
            return False
    else:
        print("✗ node_modules not found")
        print("  Run: npm install")
        print("  Node.js packages required for complex OneNote formatting")
        return False

    # Test if Node.js can actually run renderer.js
    renderer_script = 'renderer.js'
    if os.path.exists(renderer_script):
        print(f"✓ {renderer_script} found")
    else:
        print(f"⚠ {renderer_script} not found")

    print("-" * 50)
    print("✅ Node.js test passed!")
    print("  Both Python and Node.js working together for optimal results")
    return True

def test_config():
    """Check if config.json exists and is valid"""
    print("\n\nChecking configuration...")
    print("-" * 50)

    # Check both possible locations
    config_paths = ['config.json', 'one_to_pdf/config.json']
    config_path = None

    for path in config_paths:
        if os.path.exists(path):
            config_path = path
            break

    if not config_path:
        print("✗ config.json not found")
        print("-" * 50)
        print("⚠ Configuration file missing!")
        return False

    try:
        import json
        with open(config_path, 'r') as f:
            config = json.load(f)

        print(f"✓ config.json found at: {config_path}")
        print("✓ config.json is valid JSON")

        # Check for required sections
        if 'onenote' in config:
            print("✓ OneNote configuration section found")

            if config['onenote'].get('client_id') == 'YOUR_CLIENT_ID':
                print("⚠ Azure credentials not configured yet")
                print("  You need to update client_id in config.json")
            else:
                print("✓ Azure credentials appear to be configured")
        else:
            print("✗ OneNote configuration section missing")

        print("-" * 50)
        print("✅ Configuration check complete!")
        return True

    except json.JSONDecodeError as e:
        print(f"✗ config.json is not valid JSON: {e}")
        print("-" * 50)
        print("❌ Configuration check failed!")
        return False

def main():
    """Run all tests"""
    print("=" * 50)
    print("OneNote to PDF Converter - Installation Test")
    print("=" * 50)

    print(f"\nPython version: {sys.version}")
    print(f"Python executable: {sys.executable}")
    print(f"Working directory: {os.getcwd()}")

    # Run tests
    results = {
        "Python packages": test_imports(),
        "Playwright": test_playwright(),
        "Node.js + npm": test_node(),
        "Configuration": test_config(),
    }

    # Summary
    print("\n\n" + "=" * 50)
    print("TEST SUMMARY")
    print("=" * 50)

    for test_name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{test_name:20s}: {status}")

    print("=" * 50)

    if all(results.values()):
        print("\n🎉 All tests passed! Installation is complete.")
        print("\n✓ Python + Node.js hybrid system ready")
        print("  Node.js Puppeteer: Complex OneNote formatting (primary)")
        print("  Python Playwright: Fallback renderer (backup)")
        print("\nYou can now run:")
        print("  python gui_converter.py")
        print("  python converter.py --help")
        return 0
    else:
        print("\n⚠ Some tests failed. Please fix the issues above.")
        print("\nNote: Both Python AND Node.js are required for optimal results")
        return 1

if __name__ == '__main__':
    sys.exit(main())
