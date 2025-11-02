#!/usr/bin/env python3
"""
Medical Expert System - Complete GUI Application
Professional GUI interface for Symbolic AI Medical Diagnosis

Author: Ayan
Course: Artificial Intelligence
Assignment: GUI-based Medical Expert System
Date: September 24, 2025
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import sys
import os
from pathlib import Path
import threading
import time
from typing import Dict, List, Optional
import json
from datetime import datetime

# Add the current directory to Python path
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

# Import our modules
try:
    from engine.inference import MedicalInferenceEngine
    from engine.explain import MedicalExplainer
    from dialogue.manager import MedicalDialogueManager
except ImportError as e:
    print(f"Error importing modules: {e}")
    print("Make sure all required modules are available")
    sys.exit(1)

class MedicalExpertGUI:
    """
    Professional GUI Medical Expert System
    Features comprehensive symptom selection, diagnosis, and reporting
    """

    def __init__(self, root):
        """Initialize the GUI application"""
        self.root = root
        self.setup_window()

        # Application state
        self.symptom_vars = {}
        self.current_diagnosis = None
        self.diagnosis_history = []

        # Initialize components
        self.setup_styles()
        self.setup_backend()
        self.create_main_interface()

    def setup_window(self):
        """Configure the main window"""
        self.root.title("🏥 Medical Expert System - Symbolic AI")
        self.root.geometry("1200x800")
        self.root.minsize(900, 600)
        self.root.configure(bg='#f0f8ff')

        # Center the window
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")

    def setup_styles(self):
        """Setup GUI styles and themes"""
        self.style = ttk.Style()

        # Color palette
        self.colors = {
            'primary': '#2c3e50',
            'secondary': '#3498db',
            'success': '#27ae60',
            'warning': '#f39c12',
            'danger': '#e74c3c',
            'light': '#ecf0f1'
        }

        # Configure styles
        self.style.configure('Title.TLabel',
                           font=('Arial', 16, 'bold'),
                           foreground=self.colors['primary'])

        self.style.configure('Header.TLabel',
                           font=('Arial', 12, 'bold'),
                           foreground=self.colors['secondary'])

        self.style.configure('Warning.TLabel',
                           font=('Arial', 10, 'bold'),
                           foreground=self.colors['danger'])

        self.style.configure('Success.TLabel',
                           font=('Arial', 10, 'bold'),
                           foreground=self.colors['success'])

    def setup_backend(self):
        """Initialize the medical expert system"""
        try:
            kb_path = current_dir / "data" / "diseases.json"
            self.inference_engine = MedicalInferenceEngine(str(kb_path))
            self.explainer = MedicalExplainer()
            self.dialogue_manager = MedicalDialogueManager(self.inference_engine)
        except FileNotFoundError:
            messagebox.showerror("Error", "Knowledge base file not found!")
            sys.exit(1)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to initialize system: {str(e)}")
            sys.exit(1)

    def create_main_interface(self):
        """Create the main interface components"""
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky="nsew")

        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(2, weight=1)

        # Create components
        self.create_header(main_frame)
        self.create_notebook(main_frame)
        self.create_status_bar(main_frame)

    def create_header(self, parent):
        """Create application header"""
        header_frame = ttk.Frame(parent)
        header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        header_frame.columnconfigure(1, weight=1)

        # Logo placeholder
        logo_frame = ttk.Frame(header_frame, width=60, height=60)
        logo_frame.grid(row=0, column=0, padx=(0, 15))
        logo_frame.grid_propagate(False)

        # Create simple medical cross
        logo_canvas = tk.Canvas(logo_frame, width=50, height=50, bg='#3498db')
        logo_canvas.pack(expand=True)
        logo_canvas.create_rectangle(20, 15, 30, 35, fill='white', outline='white')
        logo_canvas.create_rectangle(15, 20, 35, 30, fill='white', outline='white')

        # Title section
        title_frame = ttk.Frame(header_frame)
        title_frame.grid(row=0, column=1, sticky="w")

        ttk.Label(title_frame, text="Medical Expert System", style='Title.TLabel').pack(anchor="w")
        ttk.Label(title_frame, text="Symbolic AI for Medical Diagnosis",
                 font=('Arial', 10), foreground='#7f8c8d').pack(anchor="w")

        # Warning
        ttk.Label(header_frame, text="⚠️ EDUCATIONAL PURPOSE ONLY",
                 style='Warning.TLabel').grid(row=0, column=2)

    def create_notebook(self, parent):
        """Create main notebook with tabs"""
        self.notebook = ttk.Notebook(parent)
        self.notebook.grid(row=1, column=0, sticky="nsew", pady=(0, 10))

        # Create tabs
        self.create_assessment_tab()
        self.create_results_tab()
        self.create_info_tab()

    def create_assessment_tab(self):
        """Create symptom assessment tab"""
        self.assessment_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(self.assessment_frame, text="🩺 Symptom Assessment")

        # Configure grid
        self.assessment_frame.columnconfigure(0, weight=1)
        self.assessment_frame.rowconfigure(1, weight=1)

        # Instructions
        instructions = ttk.Label(self.assessment_frame,
                               text="Please select your symptoms and their intensity levels:",
                               style='Header.TLabel')
        instructions.grid(row=0, column=0, sticky="w", pady=(0, 10))

        # Create symptom selection
        self.create_symptom_selection()

        # Buttons
        button_frame = ttk.Frame(self.assessment_frame)
        button_frame.grid(row=2, column=0, pady=(10, 0))

        ttk.Button(button_frame, text="Clear All",
                  command=self.clear_symptoms).pack(side="left", padx=(0, 10))

        ttk.Button(button_frame, text="🔍 Get Diagnosis",
                  command=self.run_diagnosis).pack(side="left")

    def create_symptom_selection(self):
        """Create symptom selection interface"""
        # Frame for symptoms
        symptom_frame = ttk.Frame(self.assessment_frame)
        symptom_frame.grid(row=1, column=0, sticky="nsew", pady=(0, 10))
        symptom_frame.columnconfigure(0, weight=1)
        symptom_frame.rowconfigure(0, weight=1)

        # Canvas for scrolling
        canvas = tk.Canvas(symptom_frame, bg='white')
        scrollbar = ttk.Scrollbar(symptom_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")

        # Get symptoms from knowledge base
        all_symptoms = set()
        for disease in self.inference_engine.diseases:
            all_symptoms.update(disease.get('required_symptoms', []))
            all_symptoms.update(disease.get('optional_symptoms', []))

        # Group symptoms
        symptom_categories = self.group_symptoms_by_category(list(all_symptoms))

        # Create symptom widgets
        row = 0
        for category, symptoms in symptom_categories.items():
            if not symptoms:
                continue

            # Category header
            category_label = ttk.Label(scrollable_frame, text=f"📋 {category.title()}",
                                     style='Header.TLabel')
            category_label.grid(row=row, column=0, columnspan=6, sticky="w", pady=(10, 5))
            row += 1

            # Symptoms
            for symptom in sorted(symptoms):
                # Symptom label
                symptom_readable = symptom.replace('_', ' ').title()
                symptom_label = ttk.Label(scrollable_frame, text=symptom_readable, width=30)
                symptom_label.grid(row=row, column=0, sticky="w", padx=(20, 10), pady=2)

                # Intensity selection
                intensity_var = tk.StringVar(value="no")
                self.symptom_vars[symptom] = intensity_var

                intensities = ["no", "mild", "moderate", "severe", "yes"]
                for j, intensity in enumerate(intensities):
                    rb = ttk.Radiobutton(scrollable_frame, text=intensity.title(),
                                       variable=intensity_var, value=intensity)
                    rb.grid(row=row, column=j+1, padx=5)

                row += 1

        # Bind mousewheel
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        canvas.bind("<MouseWheel>", _on_mousewheel)

    def create_results_tab(self):
        """Create diagnosis results tab"""
        self.results_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(self.results_frame, text="📊 Results")

        # Configure grid
        self.results_frame.columnconfigure(0, weight=1)
        self.results_frame.rowconfigure(1, weight=1)

        # Header with buttons
        header_frame = ttk.Frame(self.results_frame)
        header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        header_frame.columnconfigure(0, weight=1)

        ttk.Label(header_frame, text="Diagnosis Results", style='Title.TLabel').pack(side="left")

        button_frame = ttk.Frame(header_frame)
        button_frame.pack(side="right")

        ttk.Button(button_frame, text="💾 Save Report",
                  command=self.save_report).pack(side="left", padx=2)
        ttk.Button(button_frame, text="🗑️ Clear",
                  command=self.clear_results).pack(side="left", padx=2)

        # Results text area
        self.results_text = scrolledtext.ScrolledText(self.results_frame, wrap="word",
                                                     font=('Consolas', 10), height=30)
        self.results_text.grid(row=1, column=0, sticky="nsew")

        # Initial message
        self.results_text.insert("1.0", "No diagnosis performed yet.\n\nTo get a diagnosis:\n" +
                                "1. Go to 'Symptom Assessment' tab\n" +
                                "2. Select your symptoms\n" +
                                "3. Click 'Get Diagnosis'")
        self.results_text.config(state="disabled")

    def create_info_tab(self):
        """Create system information tab"""
        self.info_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(self.info_frame, text="ℹ️ System Info")

        ttk.Label(self.info_frame, text="System Information", style='Title.TLabel').pack(anchor="w")

        info_text = scrolledtext.ScrolledText(self.info_frame, wrap="word", height=30)
        info_text.pack(fill="both", expand=True, pady=(10, 0))

        info_content = self.get_system_info()
        info_text.insert("1.0", info_content)
        info_text.config(state="disabled")

    def create_status_bar(self, parent):
        """Create status bar"""
        status_frame = ttk.Frame(parent)
        status_frame.grid(row=2, column=0, sticky="ew")
        status_frame.columnconfigure(1, weight=1)

        # Status indicator
        self.status_indicator = tk.Label(status_frame, text="●", fg=self.colors['success'],
                                       font=('Arial', 12))
        self.status_indicator.grid(row=0, column=0, padx=(0, 5))

        # Status message
        self.status_label = ttk.Label(status_frame, text="Ready for symptom assessment")
        self.status_label.grid(row=0, column=1, sticky="w")

        # System stats
        try:
            stats = self.inference_engine.get_statistics()
            stats_text = f"KB: {stats['total_diseases']} diseases, {stats['total_symptoms']} symptoms"
        except:
            stats_text = "Knowledge Base: Loaded"

        self.stats_label = ttk.Label(status_frame, text=stats_text)
        self.stats_label.grid(row=0, column=2, sticky="e")

    def group_symptoms_by_category(self, symptoms: List[str]) -> Dict[str, List[str]]:
        """Group symptoms into logical categories"""
        categories = {
            'respiratory': ['cough', 'shortness_of_breath', 'wheezing', 'chest_pain'],
            'fever_systemic': ['fever', 'chills', 'sweating', 'fatigue', 'body_pain'],
            'gastrointestinal': ['nausea', 'vomiting', 'diarrhea', 'abdominal_pain'],
            'neurological': ['headache', 'dizziness', 'confusion', 'sensitivity_to_light'],
            'throat_nose': ['sore_throat', 'runny_nose', 'nasal_congestion', 'sneezing'],
            'skin': ['skin_rash', 'itching', 'swelling'],
            'other': []
        }

        categorized = {cat: [] for cat in categories.keys()}

        for symptom in symptoms:
            placed = False
            for category, keywords in categories.items():
                if any(keyword in symptom for keyword in keywords):
                    categorized[category].append(symptom)
                    placed = True
                    break

            if not placed:
                categorized['other'].append(symptom)

        return {cat: symp for cat, symp in categorized.items() if symp}

    def clear_symptoms(self):
        """Clear all symptom selections"""
        for var in self.symptom_vars.values():
            var.set("no")
        self.update_status("Symptoms cleared")

    def run_diagnosis(self):
        """Run medical diagnosis"""
        # Collect symptoms
        user_symptoms = {}
        symptom_count = 0

        for symptom, var in self.symptom_vars.items():
            intensity = var.get()
            user_symptoms[symptom] = intensity
            if intensity != "no":
                symptom_count += 1

        if symptom_count == 0:
            messagebox.showwarning("No Symptoms", "Please select at least one symptom.")
            return

        # Switch to results tab
        self.notebook.select(1)

        # Clear and update results
        self.results_text.config(state="normal")
        self.results_text.delete("1.0", "end")
        self.results_text.insert("1.0", "🔄 Analyzing symptoms...\n\n")
        self.results_text.update()

        # Run diagnosis in thread
        threading.Thread(target=self._perform_diagnosis, args=(user_symptoms,), daemon=True).start()

    def _perform_diagnosis(self, user_symptoms: Dict[str, str]):
        """Perform diagnosis in background thread"""
        try:
            # Simulate processing time
            time.sleep(1)

            # Run inference
            diagnoses = self.inference_engine.diagnose(user_symptoms, top_k=5)

            # Generate report
            if diagnoses:
                report = self.explainer.generate_comprehensive_report(diagnoses, user_symptoms)
                reasoning = self.explainer.explain_reasoning_process(diagnoses)
                full_report = report + "\n\n" + reasoning
            else:
                full_report = "❌ NO SIGNIFICANT DIAGNOSES FOUND\n\n"
                full_report += "Based on symptoms provided, no clear condition identified.\n"
                full_report += "Consider consulting healthcare professional."

            # Update UI in main thread
            self.root.after(0, self._update_results, full_report, diagnoses)

        except Exception as e:
            error_msg = f"❌ ERROR: {str(e)}\n\nPlease try again."
            self.root.after(0, self._update_results, error_msg, None)

    def _update_results(self, report: str, diagnoses: Optional[List]):
        """Update results display"""
        self.results_text.config(state="normal")
        self.results_text.delete("1.0", "end")
        self.results_text.insert("1.0", report)
        self.results_text.config(state="disabled")

        self.current_diagnosis = diagnoses

        if diagnoses:
            urgent_conditions = [d for d in diagnoses if d.severity in ['critical', 'high']]
            if urgent_conditions:
                messagebox.showwarning("Medical Alert",
                                     "⚠️ Urgent conditions detected!\n\n" +
                                     "\n".join([f"• {d.disease_name}" for d in urgent_conditions]))
            self.update_status(f"Diagnosis complete - {len(diagnoses)} conditions identified")
        else:
            self.update_status("No significant conditions identified")

    def save_report(self):
        """Save diagnosis report to file"""
        if not self.current_diagnosis:
            messagebox.showwarning("No Report", "No diagnosis report to save.")
            return

        filename = filedialog.asksaveasfilename(
            title="Save Report",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )

        if filename:
            try:
                content = self.results_text.get("1.0", "end")
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(content)
                messagebox.showinfo("Saved", f"Report saved successfully!")
                self.update_status(f"Report saved")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save: {str(e)}")

    def clear_results(self):
        """Clear diagnosis results"""
        self.results_text.config(state="normal")
        self.results_text.delete("1.0", "end")
        self.results_text.insert("1.0", "Results cleared.\n\nPerform new diagnosis from Symptom Assessment tab.")
        self.results_text.config(state="disabled")
        self.current_diagnosis = None
        self.update_status("Results cleared")

    def update_status(self, message: str):
        """Update status bar message"""
        self.status_label.config(text=message)

    def get_system_info(self) -> str:
        """Get system information"""
        return """🏥 MEDICAL EXPERT SYSTEM

📚 ABOUT
This educational system demonstrates Symbolic AI for medical diagnosis.
It uses rule-based reasoning to analyze symptoms and suggest diagnoses.

🧠 FEATURES
• Forward chaining inference
• Confidence scoring
• Transparent reasoning
• Comprehensive explanations
• 25+ medical conditions
• 40+ symptoms

⚙️ HOW IT WORKS
1. Select symptoms and intensities
2. System matches against knowledge base
3. Calculates confidence scores
4. Provides ranked diagnoses
5. Explains reasoning process

📊 KNOWLEDGE BASE
• Respiratory conditions
• Cardiovascular diseases
• Neurological disorders
• Gastrointestinal issues
• Infectious diseases
• ENT conditions
• General conditions

⚠️ IMPORTANT DISCLAIMER
This is an EDUCATIONAL tool for demonstrating AI concepts.
NOT for actual medical diagnosis or decision making.
Always consult healthcare professionals for medical concerns.

🔬 TECHNICAL DETAILS
• Built with Python + Tkinter
• Symbolic AI (rule-based reasoning)
• Forward chaining inference engine
• Uncertainty handling with confidence scores
• Modular architecture

👨‍💻 DEVELOPMENT
Student: Ayan
Course: Artificial Intelligence
Purpose: Educational demonstration of Symbolic AI
Date: September 2025

This project showcases the power and transparency of
Symbolic AI in creating explainable medical systems.
"""

def main():
    """Main entry point"""
    try:
        root = tk.Tk()
        app = MedicalExpertGUI(root)
        root.mainloop()
    except Exception as e:
        messagebox.showerror("Error", f"Failed to start: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
