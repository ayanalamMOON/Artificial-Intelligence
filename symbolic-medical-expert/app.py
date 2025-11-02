#!/usr/bin/env python3
"""
Medical Expert System CLI Application
Symbolic AI-based Medical Diagnosis Chatbot

Author: Ayan
Course: Artificial Intelligence
Assignment: Symbolic AI Medical Expert System
Date: September 4, 2025
"""

import os
import sys
import traceback
from pathlib import Path

# Add the current directory to Python path
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

# Import our modules
from engine.inference import MedicalInferenceEngine
from engine.explain import MedicalExplainer
from dialogue.manager import MedicalDialogueManager
from utils.helpers import (
    clear_screen, print_header, print_separator, print_warning,
    animate_thinking, pause_for_user, show_statistics, safe_exit,
    print_menu, print_about_symbolic_ai, print_system_info,
    get_user_choice
)

class MedicalExpertCLI:
    """
    Main CLI application for the Medical Expert System
    Integrates all components into a conversational interface
    """

    def __init__(self):
        """Initialize the CLI application"""
        self.kb_path = current_dir / "data" / "diseases.json"

        try:
            # Initialize core components
            self.inference_engine = MedicalInferenceEngine(str(self.kb_path))
            self.explainer = MedicalExplainer()
            self.dialogue_manager = MedicalDialogueManager(self.inference_engine)

            print("[SUCCESS] Medical Expert System initialized successfully!")

        except FileNotFoundError as e:
            print(f"[ERROR] Knowledge base file not found: {e}")
            print(f"Expected location: {self.kb_path}")
            sys.exit(1)
        except Exception as e:
            print(f"[ERROR] Error initializing system: {e}")
            traceback.print_exc()
            sys.exit(1)

    def run_diagnosis(self):
        """Run the complete medical diagnosis process"""
        try:
            clear_screen()
            print_header()
            print_warning()

            # Check if user wants to continue
            continue_choice = get_user_choice(
                "Do you want to proceed with the symptom assessment? (yes/no)",
                ['yes', 'no', 'y', 'n']
            )

            if continue_choice in ['no', 'n']:
                print("\nAssessment cancelled. Returning to main menu...")
                return

            # Collect symptoms through interactive dialogue
            print("\nStarting symptom assessment...")
            user_responses = self.dialogue_manager.collect_symptoms_interactive()

            if not user_responses:
                print("\n[ERROR] No symptoms collected. Returning to main menu...")
                return

            # Show thinking animation
            animate_thinking(3)

            # Perform inference
            print("\n[ANALYSIS] Performing medical inference analysis...")
            diagnoses = self.inference_engine.diagnose(user_responses, top_k=5)

            # Generate and display results
            clear_screen()
            print_header()

            if not diagnoses:
                print("\n[NO DIAGNOSES] NO SIGNIFICANT DIAGNOSES IDENTIFIED")
                print("Based on the symptoms provided, no clear medical condition was identified.")
                print("\n[RECOMMENDATIONS]")
                print("   • Consider comprehensive medical evaluation")
                print("   • Monitor symptoms and seek care if they worsen")
                print("   • Consult healthcare professional for persistent concerns")
            else:
                # Display comprehensive report
                report = self.explainer.generate_comprehensive_report(diagnoses, user_responses)
                print(report)

                # Show urgency assessment
                self._show_urgency_assessment(diagnoses)

            # Ask if user wants detailed explanation
            print("\n" + "="*60)
            explain_choice = get_user_choice(
                "Would you like detailed explanation of the reasoning process? (yes/no)",
                ['yes', 'no', 'y', 'n']
            )

            if explain_choice in ['yes', 'y'] and diagnoses:
                print("\n" + self.explainer.explain_reasoning_process(diagnoses))

            # Reset for next session
            self.dialogue_manager.reset_conversation()

        except KeyboardInterrupt:
            print("\n\nAssessment interrupted by user.")
        except Exception as e:
            print(f"\n[ERROR] An error occurred during diagnosis: {e}")
            print("Please try again or contact system administrator.")
            traceback.print_exc()

    def _show_urgency_assessment(self, diagnoses):
        """Show urgency assessment based on diagnoses"""
        if not diagnoses:
            return

        # Check for critical conditions
        critical_conditions = [d for d in diagnoses if d.severity == 'critical']
        high_severity = [d for d in diagnoses if d.severity == 'high']
        red_flags = []

        for diag in diagnoses[:3]:  # Check top 3 diagnoses
            red_flags.extend(diag.red_flags_present)

        print("\n[URGENCY ASSESSMENT]")
        print_separator("-", 30)

        if critical_conditions:
            print("[CRITICAL URGENCY] SEEK IMMEDIATE EMERGENCY CARE")
            print("Critical medical conditions detected:")
            for condition in critical_conditions:
                print(f"   • {condition.disease_name}")
            print("[ACTION REQUIRED] CALL EMERGENCY SERVICES IMMEDIATELY")

        elif red_flags:
            print("[HIGH URGENCY] SEEK PROMPT MEDICAL ATTENTION")
            print("Red flag symptoms detected:")
            for flag in set(red_flags):
                print(f"   • {flag.replace('_', ' ').title()}")
            print("[RECOMMENDATION] Immediate medical consultation")

        elif high_severity:
            print("[MODERATE URGENCY] MEDICAL CONSULTATION RECOMMENDED")
            print("High severity conditions possible:")
            for condition in high_severity:
                print(f"   • {condition.disease_name}")
            print("[RECOMMENDATION] Schedule medical appointment soon")

        else:
            print("[LOW URGENCY] MONITOR AND SEEK CARE IF WORSENING")
            print("No immediate critical concerns identified")
            print("Continue monitoring symptoms and seek care if they worsen")

    def show_system_info(self):
        """Display system information"""
        clear_screen()
        print_header()
        print_system_info()
        pause_for_user()

    def show_statistics(self):
        """Display knowledge base statistics"""
        clear_screen()
        print_header()

        try:
            stats = self.inference_engine.get_statistics()
            show_statistics(stats)

            # Additional detailed info
            print("\n[SYSTEM CAPABILITIES] Detailed System Capabilities:")
            print_separator("-", 40)
            print("Confidence Scoring: Advanced heuristic algorithm")
            print("Reasoning Method: Forward chaining inference")
            print("Symptom Relationships: Required, optional, exclusions")
            print("Emergency Detection: Red flag symptom identification")
            print("Prior Probabilities: Disease prevalence integration")
            print("Adaptive Questioning: Intelligent symptom prioritization")

        except Exception as e:
            print(f"[ERROR] Error retrieving statistics: {e}")

        pause_for_user()

    def show_about(self):
        """Display information about Symbolic AI"""
        clear_screen()
        print_header()
        print_about_symbolic_ai()
        pause_for_user()

    def main_menu(self):
        """Main menu loop"""
        while True:
            try:
                clear_screen()
                print_header()
                print("\nWelcome to the Symbolic AI Medical Expert System!")
                print("This educational tool demonstrates rule-based medical reasoning.")

                print_menu()

                choice = get_user_choice(
                    "Please select an option (1-5)",
                    ['1', '2', '3', '4', '5']
                )

                if choice == '1':
                    self.run_diagnosis()
                    pause_for_user()

                elif choice == '2':
                    self.show_system_info()

                elif choice == '3':
                    self.show_statistics()

                elif choice == '4':
                    self.show_about()

                elif choice == '5':
                    safe_exit()

            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                safe_exit()
            except Exception as e:
                print(f"\n[ERROR] An unexpected error occurred: {e}")
                print("Please try again.")
                pause_for_user()

def main():
    """Main entry point"""
    try:
        # Initialize and run the CLI application
        cli = MedicalExpertCLI()
        cli.main_menu()

    except KeyboardInterrupt:
        print("\n\nApplication terminated by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n[FATAL ERROR] {e}")
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
