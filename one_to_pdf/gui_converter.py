"""
OneNote to PDF Converter - GUI Application
Simple graphical interface for the converter
"""

import sys
import os
import json
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
from converter import OneNoteToPDFConverter, OneNoteAPI
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ConverterGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("OneNote to PDF Converter")
        self.root.geometry("800x700")

        self.converter = None
        self.api = OneNoteAPI()
        self.notebooks = []
        self.sections = []
        self.pages = []

        self.create_widgets()

    def create_widgets(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Title
        title_label = ttk.Label(
            main_frame,
            text="OneNote to PDF Converter",
            font=("Arial", 16, "bold")
        )
        title_label.grid(row=0, column=0, columnspan=3, pady=10)

        # Authentication section
        auth_frame = ttk.LabelFrame(main_frame, text="Authentication", padding="10")
        auth_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)

        self.auth_button = ttk.Button(
            auth_frame,
            text="Authenticate with Microsoft",
            command=self.authenticate
        )
        self.auth_button.grid(row=0, column=0, padx=5)

        self.auth_status = ttk.Label(auth_frame, text="Not authenticated", foreground="red")
        self.auth_status.grid(row=0, column=1, padx=5)

        # Selection section
        selection_frame = ttk.LabelFrame(main_frame, text="Select Content", padding="10")
        selection_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)

        # Notebook selection
        ttk.Label(selection_frame, text="Notebook:").grid(row=0, column=0, sticky=tk.W)
        self.notebook_combo = ttk.Combobox(selection_frame, width=40, state="disabled")
        self.notebook_combo.grid(row=0, column=1, padx=5, pady=2)
        self.notebook_combo.bind("<<ComboboxSelected>>", self.on_notebook_selected)

        # Section selection
        ttk.Label(selection_frame, text="Section:").grid(row=1, column=0, sticky=tk.W)
        self.section_combo = ttk.Combobox(selection_frame, width=40, state="disabled")
        self.section_combo.grid(row=1, column=1, padx=5, pady=2)
        self.section_combo.bind("<<ComboboxSelected>>", self.on_section_selected)

        # Page selection
        ttk.Label(selection_frame, text="Page:").grid(row=2, column=0, sticky=tk.W)
        self.page_combo = ttk.Combobox(selection_frame, width=40, state="disabled")
        self.page_combo.grid(row=2, column=1, padx=5, pady=2)

        self.all_pages_var = tk.BooleanVar()
        ttk.Checkbutton(
            selection_frame,
            text="Convert all pages in section",
            variable=self.all_pages_var,
            command=self.toggle_page_selection
        ).grid(row=3, column=1, sticky=tk.W, pady=2)

        # Options section
        options_frame = ttk.LabelFrame(main_frame, text="Options", padding="10")
        options_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)

        # Width option
        ttk.Label(options_frame, text="Custom Width (px):").grid(row=0, column=0, sticky=tk.W)
        self.width_var = tk.StringVar(value="Auto")
        self.width_entry = ttk.Entry(options_frame, textvariable=self.width_var, width=15)
        self.width_entry.grid(row=0, column=1, padx=5)
        ttk.Label(options_frame, text="(Leave 'Auto' for automatic)").grid(row=0, column=2, sticky=tk.W)

        # Auto-detect width
        self.auto_width_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(
            options_frame,
            text="Auto-detect content width",
            variable=self.auto_width_var
        ).grid(row=1, column=1, sticky=tk.W)

        # Output section
        output_frame = ttk.LabelFrame(main_frame, text="Output", padding="10")
        output_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)

        ttk.Label(output_frame, text="Output Path:").grid(row=0, column=0, sticky=tk.W)
        self.output_var = tk.StringVar(value="./output")
        self.output_entry = ttk.Entry(output_frame, textvariable=self.output_var, width=40)
        self.output_entry.grid(row=0, column=1, padx=5)

        ttk.Button(
            output_frame,
            text="Browse...",
            command=self.browse_output
        ).grid(row=0, column=2)

        # Convert button
        self.convert_button = ttk.Button(
            main_frame,
            text="Convert to PDF",
            command=self.start_conversion,
            state="disabled"
        )
        self.convert_button.grid(row=5, column=0, columnspan=3, pady=20)

        # Progress section
        progress_frame = ttk.LabelFrame(main_frame, text="Progress", padding="10")
        progress_frame.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)

        self.progress_bar = ttk.Progressbar(progress_frame, mode='indeterminate')
        self.progress_bar.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=5)

        self.log_text = scrolledtext.ScrolledText(progress_frame, height=10, width=70)
        self.log_text.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(6, weight=1)
        progress_frame.columnconfigure(0, weight=1)
        progress_frame.rowconfigure(1, weight=1)

    def log(self, message):
        """Add message to log window"""
        self.log_text.insert(tk.END, f"{message}\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()

    def authenticate(self):
        """Authenticate with OneNote API"""
        self.log("Starting authentication...")
        self.auth_button.config(state="disabled")

        def auth_thread():
            try:
                if self.api.authenticate():
                    self.root.after(0, self.on_auth_success)
                else:
                    self.root.after(0, self.on_auth_failure)
            except Exception as e:
                self.root.after(0, lambda: self.on_auth_error(str(e)))

        threading.Thread(target=auth_thread, daemon=True).start()

    def on_auth_success(self):
        """Handle successful authentication"""
        self.log("✓ Authentication successful!")
        self.auth_status.config(text="Authenticated", foreground="green")
        self.auth_button.config(state="disabled")

        # Load notebooks
        self.load_notebooks()

    def on_auth_failure(self):
        """Handle authentication failure"""
        self.log("✗ Authentication failed")
        self.auth_status.config(text="Authentication failed", foreground="red")
        self.auth_button.config(state="normal")
        messagebox.showerror("Error", "Authentication failed. Please try again.")

    def on_auth_error(self, error):
        """Handle authentication error"""
        self.log(f"✗ Authentication error: {error}")
        self.auth_button.config(state="normal")
        messagebox.showerror("Error", f"Authentication error: {error}")

    def load_notebooks(self):
        """Load notebooks from OneNote"""
        self.log("Loading notebooks...")

        def load_thread():
            try:
                notebooks = self.api.list_notebooks()
                self.root.after(0, lambda: self.on_notebooks_loaded(notebooks))
            except Exception as e:
                self.root.after(0, lambda: self.on_load_error(str(e)))

        threading.Thread(target=load_thread, daemon=True).start()

    def on_notebooks_loaded(self, notebooks):
        """Handle loaded notebooks"""
        self.notebooks = notebooks
        notebook_names = [nb['displayName'] for nb in notebooks]

        self.notebook_combo['values'] = notebook_names
        self.notebook_combo['state'] = 'readonly'

        self.log(f"✓ Loaded {len(notebooks)} notebooks")

    def on_notebook_selected(self, event):
        """Handle notebook selection"""
        notebook_name = self.notebook_combo.get()
        notebook = next(nb for nb in self.notebooks if nb['displayName'] == notebook_name)

        self.log(f"Loading sections from: {notebook_name}")

        def load_thread():
            try:
                sections = self.api.list_sections(notebook['id'])
                self.root.after(0, lambda: self.on_sections_loaded(sections))
            except Exception as e:
                self.root.after(0, lambda: self.on_load_error(str(e)))

        threading.Thread(target=load_thread, daemon=True).start()

    def on_sections_loaded(self, sections):
        """Handle loaded sections"""
        self.sections = sections
        section_names = [sec['displayName'] for sec in sections]

        self.section_combo['values'] = section_names
        self.section_combo['state'] = 'readonly'

        self.log(f"✓ Loaded {len(sections)} sections")

    def on_section_selected(self, event):
        """Handle section selection"""
        section_name = self.section_combo.get()
        section = next(sec for sec in self.sections if sec['displayName'] == section_name)

        self.log(f"Loading pages from: {section_name}")

        def load_thread():
            try:
                pages = self.api.list_pages(section['id'])
                self.root.after(0, lambda: self.on_pages_loaded(pages))
            except Exception as e:
                self.root.after(0, lambda: self.on_load_error(str(e)))

        threading.Thread(target=load_thread, daemon=True).start()

    def on_pages_loaded(self, pages):
        """Handle loaded pages"""
        self.pages = pages
        page_names = [page['title'] for page in pages]

        self.page_combo['values'] = page_names
        self.page_combo['state'] = 'readonly'

        self.convert_button['state'] = 'normal'

        self.log(f"✓ Loaded {len(pages)} pages")

    def on_load_error(self, error):
        """Handle loading error"""
        self.log(f"✗ Error: {error}")
        messagebox.showerror("Error", f"Failed to load data: {error}")

    def toggle_page_selection(self):
        """Toggle page selection based on all pages checkbox"""
        if self.all_pages_var.get():
            self.page_combo['state'] = 'disabled'
        else:
            self.page_combo['state'] = 'readonly'

    def browse_output(self):
        """Browse for output location"""
        if self.all_pages_var.get():
            path = filedialog.askdirectory(title="Select Output Directory")
        else:
            path = filedialog.asksaveasfilename(
                title="Save PDF As",
                defaultextension=".pdf",
                filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
            )

        if path:
            self.output_var.set(path)

    def start_conversion(self):
        """Start the conversion process"""
        # Validate inputs
        if not self.notebook_combo.get():
            messagebox.showwarning("Warning", "Please select a notebook")
            return

        if not self.section_combo.get():
            messagebox.showwarning("Warning", "Please select a section")
            return

        if not self.all_pages_var.get() and not self.page_combo.get():
            messagebox.showwarning("Warning", "Please select a page or check 'Convert all pages'")
            return

        # Disable UI
        self.convert_button['state'] = 'disabled'
        self.progress_bar.start()

        # Start conversion in thread
        def convert_thread():
            try:
                self.converter = OneNoteToPDFConverter()

                # Get parameters
                notebook = self.notebook_combo.get()
                section = self.section_combo.get()
                output = self.output_var.get()

                # Get width
                width = None
                if self.width_var.get() != "Auto":
                    try:
                        width = int(self.width_var.get())
                    except ValueError:
                        pass

                if self.all_pages_var.get():
                    # Convert all pages
                    self.root.after(0, lambda: self.log(f"Converting all pages from {section}..."))
                    self.converter.convert_section(notebook, section, output)
                    self.root.after(0, lambda: self.on_conversion_success(output))
                else:
                    # Convert single page
                    page = self.page_combo.get()
                    self.root.after(0, lambda: self.log(f"Converting {page}..."))
                    self.converter.convert_page(notebook, section, page, output, width)
                    self.root.after(0, lambda: self.on_conversion_success(output))

            except Exception as e:
                self.root.after(0, lambda: self.on_conversion_error(str(e)))
            finally:
                if self.converter:
                    self.converter.cleanup()

        threading.Thread(target=convert_thread, daemon=True).start()

    def on_conversion_success(self, output):
        """Handle successful conversion"""
        self.progress_bar.stop()
        self.convert_button['state'] = 'normal'
        self.log(f"✓ Conversion complete: {output}")
        messagebox.showinfo("Success", f"PDF created successfully!\n\n{output}")

    def on_conversion_error(self, error):
        """Handle conversion error"""
        self.progress_bar.stop()
        self.convert_button['state'] = 'normal'
        self.log(f"✗ Conversion failed: {error}")
        messagebox.showerror("Error", f"Conversion failed:\n\n{error}")


def main():
    root = tk.Tk()
    app = ConverterGUI(root)
    root.mainloop()


if __name__ == '__main__':
    main()
