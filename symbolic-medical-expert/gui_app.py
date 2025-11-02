#!/usr/bin/env python3
"""
Medical Expert System GUI Application
Symbolic AI-based Medical Diagnosis with Graphical User Interface

Author: Ayan
Course: Artificial Intelligence
Assignment: Symbolic AI Medical Expert System GUI
Date: September 24, 2025
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import sys
import os
from pathlib import Path
import threading
import time
from typing import Dict, List, Optional
import json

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
    sys.exit(1)

class MedicalExpertGUI:
    """
    Modern GUI application for the Medical Expert System
    Features a professional medical interface with symptom selection and diagnosis
    """

    def __init__(self, root):
        """Initialize the GUI application"""
        self.root = root
        self.root.title("Symbolic AI Medical Expert System")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f8ff')

        # Configure style
        self.setup_styles()

        # Initialize backend
        self.setup_backend()

        # Create GUI components
        self.create_widgets()

        # Track user selections
        self.symptom_vars = {}
        self.current_diagnosis = None

    def setup_styles(self):
        """Setup custom styles for the GUI"""
        self.style = ttk.Style()

        # Configure custom styles
        self.style.configure('Title.TLabel', font=('Arial', 16, 'bold'), foreground='#2c3e50')
        self.style.configure('Header.TLabel', font=('Arial', 12, 'bold'), foreground='#34495e')
        self.style.configure('Info.TLabel', font=('Arial', 10), foreground='#7f8c8d')
        self.style.configure('Warning.TLabel', font=('Arial', 10, 'bold'), foreground='#e74c3c')
        self.style.configure('Success.TLabel', font=('Arial', 10, 'bold'), foreground='#27ae60')

        # Button styles
        self.style.configure('Action.TButton', font=('Arial', 10, 'bold'))
        self.style.configure('Diagnosis.TButton', font=('Arial', 12, 'bold'), foreground='#2980b9')

    def setup_backend(self):
        """Initialize the medical expert system backend"""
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

    def create_widgets(self):
        """Create and layout all GUI widgets"""
        # Create main frame
        self.main_frame = ttk.Frame(self.root, padding="10")
        self.main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        self.main_frame.columnconfigure(1, weight=1)
        self.main_frame.rowconfigure(1, weight=1)

        # Create header
        self.create_header()

        # Create main content area with notebook
        self.create_notebook()

        # Create status bar
        self.create_status_bar()

    def create_header(self):
        """Create the application header"""
        header_frame = ttk.Frame(self.main_frame)
        header_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        header_frame.columnconfigure(1, weight=1)

        # Logo/Icon (placeholder)
        logo_frame = ttk.Frame(header_frame, width=60, height=60)
        logo_frame.grid(row=0, column=0, rowspan=2, padx=(0, 15))
        logo_frame.grid_propagate(False)

        # Create a simple medical cross icon
        logo_canvas = tk.Canvas(logo_frame, width=50, height=50, bg='#3498db', highlightthickness=0)
        logo_canvas.pack(expand=True)
        # Draw medical cross
        logo_canvas.create_rectangle(20, 15, 30, 35, fill='white', outline='white')
        logo_canvas.create_rectangle(15, 20, 35, 30, fill='white', outline='white')

        # Title and subtitle
        title_label = ttk.Label(header_frame, text="Medical Expert System", style='Title.TLabel')
        title_label.grid(row=0, column=1, sticky=tk.W)

        subtitle_label = ttk.Label(header_frame, text="Symbolic AI-based Medical Diagnosis Assistant", style='Info.TLabel')
        subtitle_label.grid(row=1, column=1, sticky=tk.W)

        # Warning label
        warning_label = ttk.Label(header_frame,
                                 text="⚠️ FOR EDUCATIONAL PURPOSES ONLY - NOT A SUBSTITUTE FOR PROFESSIONAL MEDICAL ADVICE",
                                 style='Warning.TLabel')
        warning_label.grid(row=0, column=2, rowspan=2, padx=10)

    def create_notebook(self):
        """Create the main notebook with different tabs"""
        self.notebook = ttk.Notebook(self.main_frame)
        self.notebook.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))

        # Create tabs
        self.create_assessment_tab()
        self.create_results_tab()
        self.create_info_tab()

    def create_assessment_tab(self):
        """Create the symptom assessment tab"""
        self.assessment_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(self.assessment_frame, text="🩺 Symptom Assessment")

        # Configure grid
        self.assessment_frame.columnconfigure(0, weight=1)
        self.assessment_frame.columnconfigure(1, weight=1)
        self.assessment_frame.rowconfigure(1, weight=1)

        # Instructions
        instructions = ttk.Label(self.assessment_frame,
                               text="Please select your symptoms and their intensity levels:",
                               style='Header.TLabel')
        instructions.grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 10))

        # Create scrollable symptom list
        self.create_symptom_selection()

        # Action buttons
        button_frame = ttk.Frame(self.assessment_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=(10, 0))

        clear_btn = ttk.Button(button_frame, text="Clear All", command=self.clear_symptoms)
        clear_btn.pack(side=tk.LEFT, padx=(0, 10))

        diagnose_btn = ttk.Button(button_frame, text="🔍 Get Diagnosis",
                                style='Diagnosis.TButton', command=self.run_diagnosis)
        diagnose_btn.pack(side=tk.LEFT)

    def create_symptom_selection(self):
        """Create the symptom selection interface"""
        # Create frame for symptom categories
        symptom_frame = ttk.Frame(self.assessment_frame)
        symptom_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        symptom_frame.columnconfigure(0, weight=1)
        symptom_frame.rowconfigure(0, weight=1)

        # Create canvas and scrollbar for scrolling
        canvas = tk.Canvas(symptom_frame, bg='white')
        scrollbar = ttk.Scrollbar(symptom_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))

        # Get all symptoms from knowledge base
        all_symptoms = set()
        for disease in self.inference_engine.diseases:
            all_symptoms.update(disease.get('required_symptoms', []))
            all_symptoms.update(disease.get('optional_symptoms', []))

        # Group symptoms by category
        symptom_categories = self.group_symptoms_by_category(list(all_symptoms))

        # Create symptom selection widgets
        row = 0
        for category, symptoms in symptom_categories.items():
            # Category header
            category_label = ttk.Label(scrollable_frame, text=f"📋 {category.title()}",
                                     style='Header.TLabel')
            category_label.grid(row=row, column=0, columnspan=4, sticky=tk.W, pady=(10, 5))
            row += 1

            # Symptoms in this category
            for i, symptom in enumerate(sorted(symptoms)):
                # Symptom label
                symptom_readable = symptom.replace('_', ' ').title()
                symptom_label = ttk.Label(scrollable_frame, text=symptom_readable)
                symptom_label.grid(row=row, column=0, sticky=tk.W, padx=(20, 10), pady=2)

                # Intensity selection
                intensity_var = tk.StringVar(value="no")
                self.symptom_vars[symptom] = intensity_var

                intensities = ["no", "mild", "moderate", "severe", "yes"]
                for j, intensity in enumerate(intensities):
                    rb = ttk.Radiobutton(scrollable_frame, text=intensity.title(),
                                       variable=intensity_var, value=intensity)
                    rb.grid(row=row, column=j+1, padx=5)

                row += 1

        # Bind mousewheel to canvas
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")

        canvas.bind("<MouseWheel>", _on_mousewheel)

    def group_symptoms_by_category(self, symptoms: List[str]) -> Dict[str, List[str]]:
        """Group symptoms into logical categories"""
        categories = {
            'respiratory': ['cough', 'shortness_of_breath', 'wheezing', 'sputum_production', 'chest_pain'],
            'fever_and_infection': ['fever', 'chills', 'sweating'],
            'gastrointestinal': ['nausea', 'vomiting', 'diarrhea', 'abdominal_pain', 'bloating'],
            'neurological': ['headache', 'dizziness', 'confusion', 'difficulty_speaking', 'sensitivity_to_light'],
            'cardiovascular': ['chest_pain', 'difficulty_breathing'],
            'general': ['fatigue', 'body_pain', 'joint_pain', 'loss_of_interest'],
            'throat_and_nose': ['sore_throat', 'runny_nose', 'nasal_congestion', 'sneezing'],
            'skin_and_allergies': ['skin_rash', 'itching', 'itchy_eyes'],
            'other': []
        }

        # Categorize symptoms
        categorized = {cat: [] for cat in categories.keys()}

        for symptom in symptoms:
            placed = False
            for category, category_symptoms in categories.items():
                if any(cat_symptom in symptom for cat_symptom in category_symptoms):
                    categorized[category].append(symptom)
                    placed = True
                    break

            if not placed:
                categorized['other'].append(symptom)

        # Remove empty categories
        return {cat: symp for cat, symp in categorized.items() if symp}

    def create_results_tab(self):
        """Create the diagnosis results tab"""
        self.results_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(self.results_frame, text="📊 Diagnosis Results")

        # Configure grid
        self.results_frame.columnconfigure(0, weight=1)
        self.results_frame.rowconfigure(1, weight=1)

        # Results header
        self.results_header = ttk.Label(self.results_frame, text="Diagnosis Results", style='Title.TLabel')
        self.results_header.grid(row=0, column=0, sticky=tk.W, pady=(0, 10))

        # Results text area
        self.results_text = scrolledtext.ScrolledText(self.results_frame, wrap=tk.WORD,
                                                     width=80, height=30, font=('Consolas', 10))
        self.results_text.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Initially show placeholder text
        self.results_text.insert(tk.END, "No diagnosis performed yet.\n\nTo get a diagnosis:\n1. Go to the 'Symptom Assessment' tab\n2. Select your symptoms and their intensities\n3. Click 'Get Diagnosis'")
        self.results_text.config(state=tk.DISABLED)

    def create_info_tab(self):
        """Create the information tab"""
        self.info_frame = ttk.Frame(self.notebook, padding="10")
        self.notebook.add(self.info_frame, text="ℹ️ System Information")

        # Configure grid
        self.info_frame.columnconfigure(0, weight=1)
        self.info_frame.rowconfigure(1, weight=1)

        # Info header
        info_header = ttk.Label(self.info_frame, text="About This System", style='Title.TLabel')
        info_header.grid(row=0, column=0, sticky=tk.W, pady=(0, 10))

        # Info text
        info_text = scrolledtext.ScrolledText(self.info_frame, wrap=tk.WORD,
                                            width=80, height=30, font=('Arial', 10))
        info_text.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # System information content
        info_content = self.get_system_info()
        info_text.insert(tk.END, info_content)
        info_text.config(state=tk.DISABLED)

    def create_status_bar(self):
        """Create the status bar"""
        self.status_frame = ttk.Frame(self.main_frame)
        self.status_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E))
        self.status_frame.columnconfigure(1, weight=1)

        # Status label
        self.status_label = ttk.Label(self.status_frame, text="Ready", style='Info.TLabel')
        self.status_label.grid(row=0, column=0, sticky=tk.W)

        # System stats
        try:
            stats = self.inference_engine.get_statistics()
            stats_text = f"Knowledge Base: {stats['total_diseases']} diseases, {stats['total_symptoms']} symptoms"
        except:
            stats_text = "Knowledge Base: Loaded successfully"

        self.stats_label = ttk.Label(self.status_frame, text=stats_text, style='Info.TLabel')
        self.stats_label.grid(row=0, column=2, sticky=tk.E)

    def clear_symptoms(self):
        """Clear all symptom selections"""
        for var in self.symptom_vars.values():
            var.set("no")
        self.update_status("Symptoms cleared")

    def run_diagnosis(self):
        """Run the medical diagnosis process"""
        # Collect selected symptoms
        user_symptoms = {}
        has_symptoms = False

        for symptom, var in self.symptom_vars.items():
            intensity = var.get()
            user_symptoms[symptom] = intensity
            if intensity != "no":
                has_symptoms = True

        if not has_symptoms:
            messagebox.showwarning("No Symptoms", "Please select at least one symptom before diagnosis.")
            return

        # Update status and switch to results tab
        self.update_status("Analyzing symptoms...")
        self.notebook.select(1)  # Switch to results tab

        # Clear previous results
        self.results_text.config(state=tk.NORMAL)
        self.results_text.delete(1.0, tk.END)

        # Show "thinking" message
        self.results_text.insert(tk.END, "🔄 Analyzing symptoms using symbolic AI reasoning...\n\n")
        self.results_text.update()

        # Run diagnosis in separate thread to avoid UI freezing
        threading.Thread(target=self._perform_diagnosis, args=(user_symptoms,), daemon=True).start()

    def _perform_diagnosis(self, user_symptoms: Dict[str, str]):
        """Perform the actual diagnosis (runs in separate thread)"""
        try:
            # Simulate thinking time
            time.sleep(2)

            # Perform inference
            diagnoses = self.inference_engine.diagnose(user_symptoms, top_k=5)

            # Generate report
            if diagnoses:
                report = self.explainer.generate_comprehensive_report(diagnoses, user_symptoms)
                reasoning = self.explainer.explain_reasoning_process(diagnoses)
                full_report = report + "\n\n" + reasoning
            else:
                full_report = "❌ NO SIGNIFICANT DIAGNOSES FOUND\n\n"
                full_report += "Based on the symptoms provided, no clear medical condition was identified.\n\n"
                full_report += "RECOMMENDATIONS:\n"
                full_report += "• Consider comprehensive medical evaluation\n"
                full_report += "• Monitor symptoms and seek care if they worsen\n"
                full_report += "• Consult healthcare professional for persistent concerns\n"

            # Update UI in main thread
            self.root.after(0, self._update_diagnosis_results, full_report, diagnoses)

        except Exception as e:
            error_msg = f"❌ ERROR DURING DIAGNOSIS\n\nAn error occurred: {str(e)}\n\nPlease try again or contact system administrator."
            self.root.after(0, self._update_diagnosis_results, error_msg, None)

    def _update_diagnosis_results(self, report: str, diagnoses: Optional[List]):
        """Update the diagnosis results in the UI (main thread)"""
        try:
            self.results_text.config(state=tk.NORMAL)
            self.results_text.delete(1.0, tk.END)
            self.results_text.insert(tk.END, report)
            self.results_text.config(state=tk.DISABLED)

            self.current_diagnosis = diagnoses

            if diagnoses:
                self.update_status(f"Diagnosis complete - {len(diagnoses)} conditions identified")
                # Check for urgent conditions
                urgent_conditions = [d for d in diagnoses if d.severity in ['critical', 'high']]
                if urgent_conditions:
                    messagebox.showwarning("Medical Alert",
                                         f"⚠️ Urgent medical attention may be required!\n\n"
                                         f"Critical/High severity conditions detected:\n" +
                                         "\n".join([f"• {d.disease_name}" for d in urgent_conditions]))
            else:
                self.update_status("Diagnosis complete - No significant conditions identified")

        except Exception as e:
            self.update_status(f"Error updating results: {str(e)}")

    def update_status(self, message: str):
        """Update the status bar message"""
        self.status_label.config(text=message)

    def get_system_info(self) -> str:
        """Get system information text"""
        return """🏥 SYMBOLIC AI MEDICAL EXPERT SYSTEM

📚 ABOUT THIS SYSTEM
This is an educational medical expert system built using Symbolic AI techniques.
It demonstrates classical AI reasoning methods for medical diagnosis.

🧠 SYMBOLIC AI FEATURES
• Rule-Based Reasoning: Uses explicit medical knowledge rules
• Forward Chaining: Starts with symptoms and infers diagnoses
• Uncertainty Handling: Confidence scores for each diagnosis
• Transparent Logic: Every decision can be explained and traced
• Expert Knowledge: Incorporates structured medical expertise

⚙️ SYSTEM ARCHITECTURE
• Knowledge Base: 25+ medical conditions with comprehensive symptom mappings
• Inference Engine: Advanced scoring algorithm with weighted symptoms
• Explanation Module: Detailed reasoning explanations for all diagnoses
• GUI Interface: User-friendly symptom selection and results display

🎯 HOW IT WORKS
1. Symptom Collection: Select symptoms and their intensity levels
2. Knowledge Matching: System matches symptoms against disease profiles
3. Confidence Scoring: Calculates likelihood of each condition using:
   • Required symptom matching (weighted 1.0)
   • Optional symptom support (weighted 0.6)
   • Exclusion criteria penalties (-0.3)
   • Red flag urgency boosts (+0.2)
   • Prior disease probabilities (blend factor)
4. Result Ranking: Orders diagnoses by confidence score
5. Explanation Generation: Provides detailed reasoning for each diagnosis

📊 KNOWLEDGE BASE STATISTICS
• Total Medical Conditions: 25+ diseases across multiple categories
• Symptom Vocabulary: 40+ unique symptoms
• Medical Categories: Respiratory, Cardiovascular, Neurological,
  Gastrointestinal, Infectious, ENT, General, and more
• Severity Levels: Low, Medium, High, Critical
• Emergency Detection: Red flag symptoms for urgent care

⚠️ EDUCATIONAL PURPOSE
This system is designed for educational demonstration of Symbolic AI techniques.
It should NOT be used for actual medical diagnosis or decision making.
Always consult qualified healthcare professionals for medical concerns.

🔬 TECHNICAL DETAILS
• Programming Language: Python 3.x
• GUI Framework: Tkinter with custom styling
• Architecture: Modular design with separate inference, explanation,
  and dialogue management components
• Knowledge Representation: JSON-based disease profiles with structured
  symptom relationships
• Reasoning Method: Forward chaining with heuristic confidence scoring

👨‍💻 DEVELOPED BY
Student: Ayan
Course: Artificial Intelligence
Institution: Academic Project
Date: September 2025

This project demonstrates the power and transparency of Symbolic AI
in creating interpretable and explainable medical reasoning systems.
"""

def main():
    """Main entry point for the GUI application"""
    try:
        # Create and configure the main window
        root = tk.Tk()

        # Set window icon (if available)
        try:
            # You can add an icon file here
            # root.iconbitmap('medical_icon.ico')
            pass
        except:
            pass

        # Create the application
        app = MedicalExpertGUI(root)

        # Start the GUI event loop
        root.mainloop()

    except Exception as e:
        messagebox.showerror("Fatal Error", f"Failed to start application: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
