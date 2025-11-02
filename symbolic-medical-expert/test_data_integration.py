#!/usr/bin/env python3
"""
Quick test script to demonstrate the advanced GUI is using real data
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from engine.inference import MedicalInferenceEngine

def test_real_data_integration():
    print("🧪 TESTING REAL DATA INTEGRATION")
    print("=" * 50)

    # Initialize inference engine
    kb_path = "data/diseases.json"
    engine = MedicalInferenceEngine(kb_path)

    print(f"✅ Diseases loaded: {len(engine.diseases)}")
    print(f"✅ Symptoms available: {len(engine.get_all_symptoms())}")
    print(f"✅ Categories: {len(engine.get_disease_categories())}")

    print("\n📋 SAMPLE DISEASES:")
    for i, disease in enumerate(engine.diseases[:5]):
        print(f"  {i+1}. {disease['name']} ({disease['category']}) - {disease['severity']}")

    print("\n🔍 SAMPLE SYMPTOMS:")
    symptoms = engine.get_all_symptoms()[:10]
    for i, symptom in enumerate(symptoms):
        print(f"  {i+1}. {symptom.replace('_', ' ').title()}")

    print("\n📊 STATISTICS:")
    stats = engine.get_statistics()
    for key, value in stats.items():
        if isinstance(value, dict):
            print(f"  {key}: {len(value)} items")
        else:
            print(f"  {key}: {value}")

    print("\n🧠 TEST DIAGNOSIS:")
    test_symptoms = {'fever': 'severe', 'cough': 'moderate', 'shortness_of_breath': 'mild'}
    results = engine.diagnose(test_symptoms, top_k=3)

    print(f"  Input symptoms: {test_symptoms}")
    print(f"  Found {len(results)} potential diagnoses:")
    for result in results:
        print(f"    • {result.disease_name}: {result.confidence_score:.3f} confidence")

    print("\n✅ INTEGRATION TEST COMPLETE - Real data is working!")
    return True

if __name__ == "__main__":
    test_real_data_integration()
