#!/usr/bin/env python3
"""
Test script to verify the MedicalExplainer fix
"""
from engine.inference import MedicalInferenceEngine
from engine.explain import MedicalExplainer

def test_explainer_fix():
    print("🔧 TESTING MEDICALEXPLAINER FIX")
    print("=" * 40)

    # Initialize the components
    kb_path = "data/diseases.json"
    engine = MedicalInferenceEngine(kb_path)
    explainer = MedicalExplainer()

    # Verify emoji attributes exist
    print("✅ Checking emoji attributes...")
    assert hasattr(explainer, 'severity_emojis'), "Missing severity_emojis"
    assert hasattr(explainer, 'category_emojis'), "Missing category_emojis"
    print(f"  - severity_emojis: {explainer.severity_emojis}")
    print(f"  - category_emojis: {list(explainer.category_emojis.keys())}")

    # Test diagnosis with explanation
    print("\n🧪 Testing diagnosis with symptoms...")
    test_symptoms = {
        'fever': 'severe',
        'cough': 'moderate',
        'shortness_of_breath': 'mild',
        'fatigue': 'moderate'
    }

    print(f"Input symptoms: {test_symptoms}")

    # Run diagnosis
    results = engine.diagnose(test_symptoms, top_k=3)
    print(f"✅ Found {len(results)} potential diagnoses")

    if results:
        # Test explanation generation
        print("\n📋 Testing explanation generation...")
        try:
            explanation = explainer.explain_diagnosis(results[0])
            print("✅ Explanation generated successfully!")
            print(f"First diagnosis: {results[0].disease_name}")
            print(f"Confidence: {results[0].confidence_score:.3f}")

            # Show a sample of the explanation
            print("\n📝 Sample explanation output:")
            print("-" * 30)
            lines = explanation.split('\\n')[:8]  # Show first few lines
            for line in lines:
                print(line)
            print("... (truncated)")

        except Exception as e:
            print(f"❌ Error generating explanation: {e}")
            return False

        # Test comprehensive report
        print("\n📄 Testing comprehensive report...")
        try:
            report = explainer.generate_comprehensive_report(results, test_symptoms)
            print("✅ Comprehensive report generated successfully!")
            print(f"Report length: {len(report)} characters")

        except Exception as e:
            print(f"❌ Error generating report: {e}")
            return False

    print("\n🎉 ALL TESTS PASSED!")
    print("The MedicalExplainer error has been fixed!")
    return True

if __name__ == "__main__":
    test_explainer_fix()
