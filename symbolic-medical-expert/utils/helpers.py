"""
Utility functions for the Medical Expert System
"""
import os
import sys
import time
from typing import Dict, Any

def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    """Print the application header"""
    print("╔" + "═" * 58 + "╗")
    print("║" + " " * 10 + "SYMBOLIC AI MEDICAL EXPERT SYSTEM" + " " * 15 + "║")
    print("║" + " " * 20 + "Educational Prototype" + " " * 17 + "║")
    print("╚" + "═" * 58 + "╝")

def print_separator(char="=", length=60):
    """Print a separator line"""
    print(char * length)

def print_warning():
    """Print important medical disclaimer"""
    print("\n[IMPORTANT MEDICAL DISCLAIMER]")
    print_separator("=", 45)
    print("This AI system is for EDUCATIONAL purposes ONLY")
    print("NOT a substitute for professional medical diagnosis")
    print("Always consult qualified healthcare providers")
    print("Seek immediate emergency care for severe symptoms")
    print("Do not delay medical treatment based on AI suggestions")
    print_separator("=", 45)

def animate_thinking(duration=2):
    """Show a thinking animation"""
    chars = ["|", "/", "-", "\\\\"]
    end_time = time.time() + duration
    i = 0

    print("[ANALYZING] Analyzing symptoms", end="", flush=True)
    while time.time() < end_time:
        print(f"\\r[ANALYZING] Analyzing symptoms {chars[i % len(chars)]}", end="", flush=True)
        time.sleep(0.2)
        i += 1

    print("\\r[COMPLETE] Analysis complete!" + " " * 10)

def format_confidence(confidence: float) -> str:
    """Format confidence score with appropriate indicator"""
    percentage = confidence * 100

    if percentage >= 80:
        return f"{percentage:.1f}% [HIGH]"
    elif percentage >= 60:
        return f"{percentage:.1f}% [MODERATE]"
    elif percentage >= 40:
        return f"{percentage:.1f}% [LOW]"
    else:
        return f"{percentage:.1f}% [MINIMAL]"

def format_severity(severity: str) -> str:
    """Format severity with appropriate indicator"""
    severity_map = {
        'low': '[LOW] Low',
        'medium': '[MEDIUM] Medium',
        'high': '[HIGH] High',
        'critical': '[CRITICAL] CRITICAL'
    }
    return severity_map.get(severity, f"[UNKNOWN] {severity.title()}")

def get_user_choice(prompt: str, valid_choices: list, case_sensitive=False) -> str:
    """Get validated user input"""
    while True:
        choice = input(f"\\n{prompt}: ").strip()

        if not case_sensitive:
            choice = choice.lower()
            valid_choices = [c.lower() for c in valid_choices]

        if choice in valid_choices:
            return choice
        else:
            print(f"[ERROR] Please choose from: {', '.join(valid_choices)}")

def pause_for_user():
    """Pause and wait for user to press Enter"""
    input("\nPress Enter to continue...")

def show_statistics(stats: Dict[str, Any]):
    """Display knowledge base statistics"""
    print("\n[KNOWLEDGE BASE STATISTICS]")
    print_separator("-", 40)
    print(f"Total Diseases: {stats['total_diseases']}")
    print(f"Total Symptoms: {stats['total_symptoms']}")
    print(f"Medical Categories: {stats['categories']}")

    print("\n[CATEGORY BREAKDOWN]")
    for category, count in stats['category_breakdown'].items():
        print(f"   {category.title()}: {count} conditions")

    print("\n[SEVERITY DISTRIBUTION]")
    for severity, count in stats['severity_distribution'].items():
        indicator = {'low': '[LOW]', 'medium': '[MEDIUM]', 'high': '[HIGH]', 'critical': '[CRITICAL]'}.get(severity, '[UNKNOWN]')
        print(f"   {indicator} {severity.title()}: {count} conditions")

def validate_file_path(file_path: str) -> bool:
    """Validate if file exists"""
    return os.path.isfile(file_path)

def safe_exit():
    """Safe exit with message"""
    print("\nThank you for using the Medical Expert System!")
    print("Remember: Always consult healthcare professionals for medical concerns.")
    print("\nThis was an educational demonstration of Symbolic AI.")
    sys.exit(0)

def print_menu():
    """Print the main menu"""
    print("\n[MAIN MENU]")
    print_separator("-", 25)
    print("1. Start Medical Diagnosis")
    print("2. View System Information")
    print("3. Show Knowledge Base Statistics")
    print("4. About Symbolic AI")
    print("5. Exit")
    print_separator("-", 25)

def print_about_symbolic_ai():
    """Print information about Symbolic AI"""
    print("\n[ABOUT SYMBOLIC AI]")
    print_separator("=", 40)
    print("Symbolic AI, also known as Classical AI or GOFAI (Good Old-Fashioned AI),")
    print("represents knowledge using symbols and logical rules.")
    print()
    print("[KEY CHARACTERISTICS]")
    print("   • Transparent and Explainable")
    print("   • Rule-based Reasoning")
    print("   • Knowledge Representation")
    print("   • Logical Inference")
    print("   • No Training Required")
    print()
    print("[COMPONENTS OF THIS EXPERT SYSTEM]")
    print("   • Knowledge Base: Medical rules and facts")
    print("   • Inference Engine: Forward chaining reasoning")
    print("   • Dialogue Manager: Intelligent questioning")
    print("   • Explanation Module: Transparent reasoning")
    print()
    print("[ADVANTAGES OVER MACHINE LEARNING]")
    print("   • Complete transparency in decision making")
    print("   • Direct encoding of expert knowledge")
    print("   • Immediate responses without training")
    print("   • Consistent and reliable behavior")
    print("   • Easy to modify and maintain")

def print_system_info():
    """Print system information"""
    print("\n[MEDICAL EXPERT SYSTEM INFORMATION]")
    print_separator("=", 50)
    print("[KNOWLEDGE BASE]")
    print("   • 30+ Medical conditions across 10 categories")
    print("   • 50+ Unique symptoms with intensity levels")
    print("   • Severity classification (Low/Medium/High/Critical)")
    print("   • Red flag detection for emergency conditions")
    print()
    print("[INFERENCE ENGINE]")
    print("   • Forward chaining symbolic reasoning")
    print("   • Confidence scoring with uncertainty handling")
    print("   • Prior probability integration")
    print("   • Exclusion criteria logic")
    print()
    print("[DIALOGUE MANAGER]")
    print("   • Adaptive and intelligent questioning")
    print("   • Symptom intensity assessment")
    print("   • Dynamic conversation flow")
    print("   • Prioritized symptom collection")
    print()
    print("[EXPLANATION MODULE]")
    print("   • Complete reasoning transparency")
    print("   • Detailed scoring breakdown")
    print("   • Medical advice and recommendations")
    print("   • Differential diagnosis analysis")
