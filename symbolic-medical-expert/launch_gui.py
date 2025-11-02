#!/usr/bin/env python3
"""
Medical Expert System GUI Launcher
Simple launcher for the GUI application

Author: Ayan
Date: September 24, 2025
"""

import sys
import os
from pathlib import Path

def main():
    """Launch the GUI application"""
    print("🏥 Medical Expert System - GUI Launcher")
    print("=" * 50)

    # Check if we're in the correct directory
    current_dir = Path(__file__).parent

    # Check for required files
    required_files = [
        "data/diseases.json",
        "engine/inference.py",
        "engine/explain.py",
        "dialogue/manager.py"
    ]

    missing_files = []
    for file_path in required_files:
        if not (current_dir / file_path).exists():
            missing_files.append(file_path)

    if missing_files:
        print("❌ Missing required files:")
        for file in missing_files:
            print(f"   • {file}")
        print("\nPlease ensure all system files are present.")
        return False

    print("✅ All required files found")
    print("🚀 Starting GUI application...")

    try:
        # Import and run the GUI
        from medical_gui import main as gui_main
        gui_main()

    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Please ensure all Python dependencies are installed.")
        return False
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        return False

    return True

if __name__ == "__main__":
    success = main()
    if not success:
        input("Press Enter to exit...")
        sys.exit(1)
