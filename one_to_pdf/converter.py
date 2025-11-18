"""
OneNote to PDF Converter - Main Python Module
Handles OneNote API interaction and PDF generation
"""

import os
import sys
import json
import argparse
import logging
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Optional, Tuple
import requests
from bs4 import BeautifulSoup
import subprocess
import tempfile
import shutil
from PIL import Image
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from PyPDF2 import PdfWriter, PdfReader
import msal

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class OneNoteAPI:
    """Handle OneNote API authentication and data retrieval"""

    def __init__(self, config_path='config.json'):
        with open(config_path, 'r') as f:
            self.config = json.load(f)['onenote']

        self.access_token = None
        self.base_url = 'https://graph.microsoft.com/v1.0/me/onenote'

    def authenticate(self):
        """Authenticate with Microsoft Graph API"""
        try:
            # Initialize MSAL Public Client Application
            # For device code flow, we don't need redirect_uri, but some Azure configs may require it
            app = msal.PublicClientApplication(
                self.config['client_id'],
                authority=f"https://login.microsoftonline.com/{self.config['tenant_id']}"
            )

            logger.info(f"Initializing authentication with client_id: {self.config['client_id'][:8]}...")

            # Try to get token from cache
            accounts = app.get_accounts()
            if accounts:
                result = app.acquire_token_silent(self.config['scopes'], account=accounts[0])
            else:
                result = None

            # If no cached token, get new one
            if not result:
                flow = app.initiate_device_flow(scopes=self.config['scopes'])
                if 'user_code' not in flow:
                    raise ValueError(f"Failed to create device flow: {flow.get('error_description', 'Unknown error')}")

                # Display the authentication instructions
                print("\n" + "="*60)
                print("MICROSOFT AUTHENTICATION REQUIRED")
                print("="*60)
                print(f"\n1. Open your browser and go to: {flow['verification_uri']}")
                print(f"2. Enter this code: {flow['user_code']}")
                print(f"\n   Device Code: {flow['user_code']}")
                print(f"   URL: {flow['verification_uri']}")
                print("\n3. Sign in with your Microsoft account")
                print("4. Return here - the app will continue automatically")
                print("="*60 + "\n")

                result = app.acquire_token_by_device_flow(flow)

            if 'access_token' in result:
                self.access_token = result['access_token']
                logger.info("Authentication successful")

                # Show authenticated user info
                self._show_authenticated_user()
                return True
            else:
                logger.error(f"Authentication failed: {result.get('error_description')}")
                return False

        except Exception as e:
            logger.error(f"Authentication error: {e}")
            return False

    def _show_authenticated_user(self):
        """Display authenticated user information"""
        try:
            response = requests.get(
                "https://graph.microsoft.com/v1.0/me",
                headers=self._get_headers()
            )
            if response.status_code == 200:
                user = response.json()
                print(f"\n✓ Authenticated as: {user.get('displayName', 'Unknown User')}")
                print(f"  Email: {user.get('mail') or user.get('userPrincipalName', 'N/A')}")
                logger.info(f"Authenticated as: {user.get('displayName')} ({user.get('userPrincipalName')})")
            else:
                logger.warning(f"Could not retrieve user info: {response.status_code}")
        except Exception as e:
            logger.warning(f"Could not retrieve user info: {e}")

    def _get_headers(self):
        """Get HTTP headers with authentication"""
        return {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json'
        }

    def list_notebooks(self) -> List[Dict]:
        """List all OneNote notebooks - tries multiple endpoints"""

        # Try different API endpoints in order
        endpoints = [
            ("v1.0/me/onenote/notebooks", "Standard OneNote API"),
            ("beta/me/onenote/notebooks", "Beta OneNote API"),
            ("v1.0/me/drive/root:/Documents/OneNote Notebooks", "OneDrive OneNote location"),
        ]

        notebooks = []
        last_error = None

        for endpoint, description in endpoints:
            try:
                logger.info(f"Trying endpoint: {description}")
                url = f"https://graph.microsoft.com/{endpoint}"

                response = requests.get(url, headers=self._get_headers())

                if response.status_code == 200:
                    data = response.json()

                    # Handle different response formats
                    if 'value' in data:
                        notebooks = data['value']
                        logger.info(f"✓ Found {len(notebooks)} notebook(s) using {description}")
                        print(f"\n✓ Found {len(notebooks)} notebook(s)")
                        return notebooks
                    elif 'children' in data:  # OneDrive response format
                        children = data['children']
                        logger.info(f"✓ Found {len(children)} OneNote items in OneDrive")
                        return self._parse_onedrive_notebooks(children)
                    else:
                        logger.warning(f"Unexpected response format from {description}")
                        continue

                elif response.status_code == 404:
                    logger.info(f"✗ No data at {description} (404)")
                    last_error = f"404 - {description}"
                    continue

                else:
                    logger.warning(f"✗ {description} returned {response.status_code}")
                    last_error = f"{response.status_code} - {description}"
                    continue

            except Exception as e:
                logger.warning(f"Error trying {description}: {e}")
                last_error = str(e)
                continue

        # If we get here, no endpoint worked
        logger.error("Could not find OneNote notebooks using any API endpoint")
        print("\n⚠ Could not find OneNote notebooks!")
        print("\nPossible solutions:")
        print("1. Open https://www.onenote.com and sign in")
        print("2. Create a test notebook if you don't have any")
        print("3. Wait 2-3 minutes for sync")
        print("4. Make sure you're using the correct Microsoft account")
        print(f"\nLast error: {last_error}")

        return []

    def _parse_onedrive_notebooks(self, items: List[Dict]) -> List[Dict]:
        """Parse OneNote notebooks from OneDrive format"""
        notebooks = []
        for item in items:
            if item.get('name', '').endswith('.one') or item.get('folder'):
                # Convert OneDrive format to OneNote format
                notebooks.append({
                    'id': item.get('id'),
                    'displayName': item.get('name', 'Unnamed').replace('.one', ''),
                    'self': item.get('webUrl'),
                    'source': 'OneDrive'
                })
        logger.info(f"Parsed {len(notebooks)} notebooks from OneDrive")
        return notebooks

    def list_sections(self, notebook_id: str) -> List[Dict]:
        """List sections in a notebook - tries multiple endpoints"""
        endpoints = [
            f"https://graph.microsoft.com/v1.0/me/onenote/notebooks/{notebook_id}/sections",
            f"https://graph.microsoft.com/beta/me/onenote/notebooks/{notebook_id}/sections",
        ]

        for url in endpoints:
            try:
                response = requests.get(url, headers=self._get_headers())
                if response.status_code == 200:
                    data = response.json()
                    if 'value' in data:
                        return data['value']
            except:
                continue

        logger.error(f"Could not get sections for notebook {notebook_id}")
        return []

    def list_pages(self, section_id: str) -> List[Dict]:
        """List pages in a section - tries multiple endpoints"""
        endpoints = [
            f"https://graph.microsoft.com/v1.0/me/onenote/sections/{section_id}/pages",
            f"https://graph.microsoft.com/beta/me/onenote/sections/{section_id}/pages",
        ]

        for url in endpoints:
            try:
                response = requests.get(url, headers=self._get_headers())
                if response.status_code == 200:
                    data = response.json()
                    if 'value' in data:
                        return data['value']
            except:
                continue

        logger.error(f"Could not get pages for section {section_id}")
        return []

    def get_page_content(self, page_id: str) -> str:
        """Get HTML content of a page - tries multiple endpoints"""
        endpoints = [
            f"https://graph.microsoft.com/v1.0/me/onenote/pages/{page_id}/content",
            f"https://graph.microsoft.com/beta/me/onenote/pages/{page_id}/content",
        ]

        for url in endpoints:
            try:
                response = requests.get(url, headers=self._get_headers())
                if response.status_code == 200:
                    return response.text
            except:
                continue

        raise ValueError(f"Could not get content for page {page_id}")

    def find_page(self, notebook_name: str, section_name: str, page_name: str) -> Optional[Dict]:
        """Find a specific page by notebook, section, and page name"""
        notebooks = self.list_notebooks()

        for notebook in notebooks:
            if notebook['displayName'] == notebook_name:
                sections = self.list_sections(notebook['id'])

                for section in sections:
                    if section['displayName'] == section_name:
                        pages = self.list_pages(section['id'])

                        for page in pages:
                            if page['title'] == page_name:
                                return page
        return None


class HTMLRenderer:
    """Handle HTML rendering using JavaScript"""

    def __init__(self, config_path='config.json'):
        with open(config_path, 'r') as f:
            self.config = json.load(f)['rendering']

        self.temp_dir = tempfile.mkdtemp()

    def detect_content_width(self, html_content: str) -> int:
        """Detect the actual width needed for content"""
        soup = BeautifulSoup(html_content, 'html.parser')

        # Look for style attributes that might indicate width
        max_width = self.config['default_width']

        # Check for tables, images, and other elements with width
        for element in soup.find_all(['table', 'img', 'div']):
            style = element.get('style', '')
            if 'width' in style:
                try:
                    width = int(''.join(filter(str.isdigit, style.split('width')[1].split(';')[0])))
                    max_width = max(max_width, width)
                except:
                    pass

        return min(max_width, self.config['max_width'])

    def prepare_html(self, html_content: str, width: Optional[int] = None) -> str:
        """Prepare HTML with proper styling for rendering"""
        if width is None:
            width = self.detect_content_width(html_content) if self.config['auto_detect_width'] else self.config['default_width']

        soup = BeautifulSoup(html_content, 'html.parser')

        # Add meta tags and styling
        html_template = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <style>
                body {{
                    margin: 0;
                    padding: 20px;
                    width: {width}px;
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    background: white;
                }}

                img {{
                    max-width: 100%;
                    height: auto;
                }}

                table {{
                    border-collapse: collapse;
                    width: auto;
                    max-width: 100%;
                }}

                td, th {{
                    border: 1px solid #ddd;
                    padding: 8px;
                }}

                pre {{
                    white-space: pre-wrap;
                    word-wrap: break-word;
                }}

                /* Preserve OneNote-specific formatting */
                .page-title {{
                    font-size: 24px;
                    font-weight: bold;
                    margin-bottom: 20px;
                }}

                .content-area {{
                    min-height: 100%;
                }}
            </style>
        </head>
        <body>
            {soup.prettify()}
        </body>
        </html>
        """

        return html_template

    def render_to_image(self, html_content: str, output_path: str, width: Optional[int] = None) -> Tuple[str, int, int]:
        """Render HTML to image using Node.js Puppeteer for complex formatting"""
        html_path = os.path.join(self.temp_dir, 'page.html')

        # Prepare and save HTML
        prepared_html = self.prepare_html(html_content, width)
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(prepared_html)

        # Try Node.js renderer first (best for complex OneNote formatting)
        js_script = os.path.join(os.path.dirname(__file__), 'renderer.js')

        if os.path.exists(js_script):
            cmd = [
                'node',
                js_script,
                html_path,
                output_path,
                str(width or self.config['default_width']),
                str(self.config['scale_factor'])
            ]

            try:
                result = subprocess.run(cmd, capture_output=True, text=True, check=True, timeout=60)
                logger.info(f"Node.js Puppeteer renderer: {result.stdout}")

                # Get actual dimensions
                img = Image.open(output_path)
                return output_path, img.width, img.height

            except (subprocess.CalledProcessError, subprocess.TimeoutExpired, FileNotFoundError) as e:
                logger.warning(f"Node.js renderer failed: {e}, falling back to Python Playwright")

        # Fallback to Python Playwright if Node.js fails
        try:
            from playwright.sync_api import sync_playwright

            logger.info("Using Python Playwright fallback renderer")

            with sync_playwright() as p:
                browser = p.chromium.launch(headless=True)
                page = browser.new_page()

                # Set viewport
                page.set_viewport_size({
                    "width": width or self.config['default_width'],
                    "height": self.config['default_height']
                })

                # Load HTML
                page.goto(f"file://{os.path.abspath(html_path)}")
                page.wait_for_load_state("networkidle")

                # Get actual content dimensions
                dimensions = page.evaluate("""() => {
                    const body = document.body;
                    const html = document.documentElement;
                    return {
                        width: Math.max(body.scrollWidth, body.offsetWidth,
                                      html.clientWidth, html.scrollWidth, html.offsetWidth),
                        height: Math.max(body.scrollHeight, body.offsetHeight,
                                       html.clientHeight, html.scrollHeight, html.offsetHeight)
                    };
                }""")

                # Update viewport to match content
                page.set_viewport_size({
                    "width": dimensions['width'],
                    "height": dimensions['height']
                })

                # Take screenshot
                page.screenshot(
                    path=output_path,
                    full_page=True,
                    type='png'
                )

                browser.close()

            # Get actual dimensions
            img = Image.open(output_path)
            return output_path, img.width, img.height

        except Exception as e:
            logger.error(f"Both Node.js and Python rendering failed: {e}")
            raise

    def cleanup(self):
        """Clean up temporary files"""
        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)


class PDFGenerator:
    """Generate PDF from rendered images"""

    def __init__(self, config_path='config.json'):
        with open(config_path, 'r') as f:
            self.config = json.load(f)['pdf']

    def create_pdf(self, image_path: str, output_pdf: str, img_width: int, img_height: int):
        """Create PDF from a single image"""
        # Calculate PDF page size based on image dimensions
        dpi = 72  # ReportLab default
        page_width = (img_width / dpi) * inch
        page_height = (img_height / dpi) * inch

        # Create PDF
        c = canvas.Canvas(output_pdf, pagesize=(page_width, page_height))

        # Add image to PDF
        c.drawImage(
            image_path,
            0, 0,
            width=page_width,
            height=page_height,
            preserveAspectRatio=True
        )

        c.save()
        logger.info(f"PDF created: {output_pdf}")

    def merge_pdfs(self, pdf_paths: List[str], output_pdf: str):
        """Merge multiple PDFs into one"""
        pdf_writer = PdfWriter()

        for pdf_path in pdf_paths:
            pdf_reader = PdfReader(pdf_path)
            for page in pdf_reader.pages:
                pdf_writer.add_page(page)

        with open(output_pdf, 'wb') as output_file:
            pdf_writer.write(output_file)

        logger.info(f"Merged PDF created: {output_pdf}")


class OneNoteToPDFConverter:
    """Main converter class"""

    def __init__(self, config_path='config.json'):
        self.config_path = config_path
        self.api = OneNoteAPI(config_path)
        self.renderer = HTMLRenderer(config_path)
        self.pdf_gen = PDFGenerator(config_path)

    def convert_page(self, notebook_name: str, section_name: str, page_name: str,
                    output_pdf: str, width: Optional[int] = None):
        """Convert a single OneNote page to PDF"""
        logger.info(f"Converting page: {notebook_name}/{section_name}/{page_name}")

        # Authenticate
        if not self.api.authenticate():
            raise Exception("Authentication failed")

        # Find and get page
        page = self.api.find_page(notebook_name, section_name, page_name)
        if not page:
            raise Exception(f"Page not found: {page_name}")

        html_content = self.api.get_page_content(page['id'])

        # Render to image
        temp_image = os.path.join(self.renderer.temp_dir, 'page.png')
        image_path, img_width, img_height = self.renderer.render_to_image(
            html_content, temp_image, width
        )

        # Create PDF
        self.pdf_gen.create_pdf(image_path, output_pdf, img_width, img_height)

        logger.info(f"Conversion complete: {output_pdf}")
        return output_pdf

    def convert_section(self, notebook_name: str, section_name: str, output_dir: str):
        """Convert all pages in a section"""
        if not self.api.authenticate():
            raise Exception("Authentication failed")

        os.makedirs(output_dir, exist_ok=True)

        # Find notebook and section
        notebooks = self.api.list_notebooks()
        notebook = next((n for n in notebooks if n['displayName'] == notebook_name), None)
        if not notebook:
            raise Exception(f"Notebook not found: {notebook_name}")

        sections = self.api.list_sections(notebook['id'])
        section = next((s for s in sections if s['displayName'] == section_name), None)
        if not section:
            raise Exception(f"Section not found: {section_name}")

        # Convert each page
        pages = self.api.list_pages(section['id'])
        pdf_paths = []

        for i, page in enumerate(pages):
            logger.info(f"Converting page {i+1}/{len(pages)}: {page['title']}")

            html_content = self.api.get_page_content(page['id'])
            temp_image = os.path.join(self.renderer.temp_dir, f'page_{i}.png')

            image_path, img_width, img_height = self.renderer.render_to_image(
                html_content, temp_image
            )

            pdf_path = os.path.join(output_dir, f"{page['title']}.pdf")
            self.pdf_gen.create_pdf(image_path, pdf_path, img_width, img_height)
            pdf_paths.append(pdf_path)

        logger.info(f"Converted {len(pdf_paths)} pages to {output_dir}")
        return pdf_paths

    def cleanup(self):
        """Clean up temporary files"""
        self.renderer.cleanup()


def main():
    parser = argparse.ArgumentParser(description='Convert OneNote pages to PDF')
    parser.add_argument('--notebook', required=True, help='Notebook name')
    parser.add_argument('--section', required=True, help='Section name')
    parser.add_argument('--page', help='Page name (optional, converts all if not specified)')
    parser.add_argument('--output', help='Output PDF file')
    parser.add_argument('--output-dir', help='Output directory for multiple pages')
    parser.add_argument('--width', type=int, help='Custom page width')
    parser.add_argument('--config', default='config.json', help='Config file path')

    args = parser.parse_args()

    converter = OneNoteToPDFConverter(args.config)

    try:
        if args.page:
            # Convert single page
            output = args.output or f"{args.page}.pdf"
            converter.convert_page(
                args.notebook,
                args.section,
                args.page,
                output,
                args.width
            )
            print(f"✓ Successfully converted to: {output}")
        else:
            # Convert entire section
            output_dir = args.output_dir or './output'
            converter.convert_section(
                args.notebook,
                args.section,
                output_dir
            )
            print(f"✓ Successfully converted all pages to: {output_dir}")

    except Exception as e:
        logger.error(f"Conversion failed: {e}")
        sys.exit(1)

    finally:
        converter.cleanup()


if __name__ == '__main__':
    main()
