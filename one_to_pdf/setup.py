"""Setup script for OneNote to PDF Converter"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="onenote-to-pdf-converter",
    version="1.0.0",
    author="Your Name",
    description="Convert OneNote pages to PDF while preserving formatting and wide content",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/onenote-to-pdf",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Office/Business",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "requests>=2.31.0",
        "beautifulsoup4>=4.12.0",
        "Pillow>=10.0.0",
        "reportlab>=4.0.0",
        "msal>=1.24.0",
        "playwright>=1.40.0",
    ],
    entry_points={
        "console_scripts": [
            "onenote2pdf=converter:main",
            "onenote2pdf-gui=gui_converter:main",
        ],
    },
)
