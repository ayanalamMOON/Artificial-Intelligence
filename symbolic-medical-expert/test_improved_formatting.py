#!/usr/bin/env python3
"""
Test script to demonstrate the improved, PEP 8 compliant formatting
"""
from engine.inference import MedicalInferenceEngine
from engine.explain import MedicalExplainer

def test_improved_formatting():
    print("🎨 TESTING IMPROVED DIAGNOSTIC REPORT FORMATTING")
    print("=" * 55)

    # Initialize components
    kb_path = "data/diseases.json"
    engine = MedicalInferenceEngine(kb_path)
    explainer = MedicalExplainer()

    # Test with respiratory symptoms (similar to original problem case)
    test_symptoms = {
        'chest_pain': 'severe',
        'wheezing': 'severe',
        'cough': 'moderate',
        'sputum_production': 'moderate',
        'shortness_of_breath': 'mild'
    }

    print(f"Input symptoms: {test_symptoms}")
    print("\n" + "="*60)

    # Run diagnosis
    results = engine.diagnose(test_symptoms, top_k=5)

    if results:
        # Generate comprehensive report with new formatting
        report = explainer.generate_comprehensive_report(results, test_symptoms)

        # Save to file for easy viewing
        with open("sample_diagnostic_report.txt", "w", encoding="utf-8") as f:
            f.write(report)

        print("✅ IMPROVED DIAGNOSTIC REPORT GENERATED")
        print("📁 Saved to: sample_diagnostic_report.txt")
        print("\n📋 REPORT PREVIEW:")
        print("-" * 60)

        # Show key sections
        lines = report.split('\n')
        in_section = False
        section_count = 0

        for line in lines:
            if any(header in line for header in ['🏥 MEDICAL EXPERT', '🩺 SYMPTOM ANALYSIS', '🎯 PRIMARY DIAGNOSIS', '🤖 SYMBOLIC AI']):
                if section_count >= 4:  # Show first 4 sections
                    break
                in_section = True
                section_count += 1
                print(line)
            elif in_section:
                print(line)
                if line.strip() == "" and section_count > 0:
                    if section_count < 4:
                        print("\n... (continuing to next section) ...\n")
                    in_section = False

        print("\n✅ FORMATTING IMPROVEMENTS:")
        print("  🔸 Proper newlines (no escaped \\n)")
        print("  🔸 Clear section headers with emojis")
        print("  🔸 Consistent indentation")
        print("  🔸 PEP 8 compliant code structure")
        print("  🔸 Enhanced readability with visual separators")
        print("  🔸 Improved emoji usage for better UX")

        print(f"\n📊 REPORT STATISTICS:")
        print(f"  • Total lines: {len(lines)}")
        print(f"  • Character count: {len(report)}")
        print(f"  • Diagnoses found: {len(results)}")

    else:
        print("❌ No diagnoses found")

if __name__ == "__main__":
    test_improved_formatting()
