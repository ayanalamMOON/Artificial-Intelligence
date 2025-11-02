"""
Dialogue Manager - Intelligent Conversation Flow for Medical Diagnosis
"""
import os
import sys
from typing import Dict, List, Set
from collections import defaultdict

# Add the parent directory to the path so we can import from engine
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from engine.inference import MedicalInferenceEngine

class MedicalDialogueManager:
    """
    Manages conversational flow for medical symptom collection
    Uses adaptive questioning strategy for efficient diagnosis
    """

    def __init__(self, inference_engine: MedicalInferenceEngine):
        self.engine = inference_engine
        self.user_responses = {}
        self.conversation_history = []
        self.asked_symptoms = set()

        # Question templates for natural conversation
        self.question_templates = {
            'fever': "Are you experiencing fever or elevated body temperature?",
            'cough': "Do you have a cough?",
            'headache': "Are you experiencing headaches?",
            'chest_pain': "Do you have chest pain or discomfort?",
            'shortness_of_breath': "Are you experiencing shortness of breath or difficulty breathing?",
            'nausea': "Are you feeling nauseous or sick to your stomach?",
            'vomiting': "Have you been vomiting?",
            'diarrhea': "Are you experiencing diarrhea?",
            'abdominal_pain': "Do you have abdominal or stomach pain?",
            'fatigue': "Are you feeling unusually tired or fatigued?",
            'dizziness': "Are you experiencing dizziness or lightheadedness?",
            'sore_throat': "Do you have a sore throat?",
            'runny_nose': "Do you have a runny or stuffy nose?",
            'body_pain': "Are you experiencing body aches or muscle pain?",
            'joint_pain': "Do you have joint pain?",
            'skin_rash': "Do you have any skin rash or unusual spots?",
            'sensitivity_to_light': "Are your eyes sensitive to light?",
            'difficulty_speaking': "Are you having difficulty speaking or slurred speech?",
            'confusion': "Are you experiencing confusion or disorientation?",
            'sweating': "Are you experiencing excessive sweating?",
            'chills': "Are you experiencing chills?",
            'loss_of_taste': "Have you lost your sense of taste?",
            'loss_of_smell': "Have you lost your sense of smell?",
            'frequent_urination': "Are you urinating more frequently than usual?",
            'painful_urination': "Is urination painful or burning?",
            'excessive_thirst': "Are you experiencing excessive thirst?",
            'blurred_vision': "Is your vision blurred?",
            'weight_loss': "Have you experienced unexplained weight loss?",
            'rapid_heartbeat': "Is your heart beating rapidly or irregularly?",
            'anxiety': "Are you feeling anxious or worried?",
            'persistent_sadness': "Are you experiencing persistent sadness?",
            'loss_of_interest': "Have you lost interest in activities you usually enjoy?",
            'sleep_disturbances': "Are you having trouble sleeping?",
            'difficulty_concentrating': "Are you having difficulty concentrating?",
            'wheezing': "Are you wheezing when breathing?",
            'sneezing': "Are you sneezing frequently?",
            'nasal_congestion': "Is your nose congested or blocked?",
            'facial_pain': "Do you have facial pain or pressure?",
            'swollen_lymph_nodes': "Do you have swollen lymph nodes?",
            'itchy_eyes': "Are your eyes itchy?",
            'neck_pain': "Do you have neck pain or stiffness?",
            'back_pain': "Do you have back pain?",
            'muscle_tension': "Do you feel muscle tension or tightness?",
            'restlessness': "Are you feeling restless or unable to sit still?",
            'excessive_worry': "Are you worrying excessively about things?"
        }

    def _get_symptom_informativeness(self) -> Dict[str, float]:
        """
        Calculate informativeness of each symptom based on how discriminative it is
        Less common symptoms are more informative
        """
        symptom_frequency = defaultdict(int)

        # Count how many diseases each symptom appears in
        for disease in self.engine.diseases:
            for symptom in disease['required'] + disease['optional']:
                symptom_frequency[symptom] += 1

        total_diseases = len(self.engine.diseases)

        # Calculate informativeness (inverse frequency)
        informativeness = {}
        for symptom, freq in symptom_frequency.items():
            # More informative if appears in fewer diseases
            informativeness[symptom] = 1.0 - (freq / total_diseases)

        return informativeness

    def _get_urgency_symptoms(self) -> Set[str]:
        """Get list of high-urgency symptoms (red flags)"""
        urgent_symptoms = set()
        for disease in self.engine.diseases:
            urgent_symptoms.update(disease['red_flags'])
        return urgent_symptoms

    def _select_next_symptoms(self, num_symptoms: int = 8) -> List[str]:
        """
        Intelligently select next symptoms to ask about
        Prioritizes: 1) Red flags, 2) Informative symptoms, 3) Common symptoms
        """
        all_symptoms = self.engine.get_all_symptoms()
        remaining_symptoms = [s for s in all_symptoms if s not in self.asked_symptoms]

        if not remaining_symptoms:
            return []

        # Get urgency and informativeness scores
        urgent_symptoms = self._get_urgency_symptoms()
        informativeness = self._get_symptom_informativeness()

        # Score each remaining symptom
        symptom_scores = []
        for symptom in remaining_symptoms:
            score = 0.0

            # High priority for red flags
            if symptom in urgent_symptoms:
                score += 10.0

            # Add informativeness score
            score += informativeness.get(symptom, 0.5) * 5.0

            # Bonus for symptoms we have good questions for
            if symptom in self.question_templates:
                score += 1.0

            symptom_scores.append((symptom, score))

        # Sort by score and return top symptoms
        symptom_scores.sort(key=lambda x: x[1], reverse=True)
        return [symptom for symptom, _ in symptom_scores[:num_symptoms]]

    def _ask_symptom_question(self, symptom: str) -> str:
        """Ask a natural language question about a symptom"""
        # Use custom question if available, otherwise generate generic one
        if symptom in self.question_templates:
            question = self.question_templates[symptom]
        else:
            # Generate generic question
            readable_symptom = symptom.replace('_', ' ')
            question = f"Are you experiencing {readable_symptom}?"

        return question

    def _get_intensity_clarification(self, symptom: str) -> str:
        """Get intensity clarification for a present symptom"""
        readable_symptom = symptom.replace('_', ' ')
        while True:
            print(f"\\nHow would you rate the intensity of your {readable_symptom}?")
            print("Options: mild / moderate / severe")
            intensity = input("Intensity: ").strip().lower()

            if intensity in ['mild', 'moderate', 'severe']:
                return intensity
            else:
                print("❌ Please enter: mild, moderate, or severe")

    def collect_symptoms_interactive(self) -> Dict[str, str]:
        """
        Conduct interactive symptom collection conversation
        """
        print("\\n🏥 **MEDICAL EXPERT SYSTEM - SYMPTOM ASSESSMENT**")
        print("=" * 55)
        print("I'll ask you about various symptoms to help with diagnosis.")
        print("Please answer honestly and accurately.")
        print("\\n📋 **Instructions:**")
        print("• Answer 'yes' if you have the symptom")
        print("• Answer 'no' if you don't have the symptom")
        print("• I'll ask for intensity (mild/moderate/severe) if you answer 'yes'")
        print("• You can type 'quit' to stop at any time")
        print("\\n" + "="*55)

        # Start with most important symptoms
        round_1_symptoms = self._select_next_symptoms(8)

        for symptom in round_1_symptoms:
            if symptom in self.asked_symptoms:
                continue

            question = self._ask_symptom_question(symptom)

            while True:
                print(f"\\n❓ {question}")
                response = input("Your answer (yes/no): ").strip().lower()

                if response == 'quit':
                    print("\\n👋 Thank you. Ending assessment...")
                    return self.user_responses

                if response in ['yes', 'y']:
                    # Get intensity for positive responses
                    intensity = self._get_intensity_clarification(symptom)
                    self.user_responses[symptom] = intensity
                    self.asked_symptoms.add(symptom)
                    break
                elif response in ['no', 'n']:
                    self.user_responses[symptom] = 'no'
                    self.asked_symptoms.add(symptom)
                    break
                else:
                    print("❌ Please answer 'yes' or 'no'")

        # Check if we have enough information for preliminary diagnosis
        if len([r for r in self.user_responses.values() if r != 'no']) >= 2:
            print("\\n🔍 **Preliminary Analysis**")
            print("Let me ask a few more targeted questions based on your symptoms...")

            # Get preliminary diagnosis to guide further questions
            preliminary_diagnoses = self.engine.diagnose(self.user_responses, top_k=3)

            # Collect additional symptoms from top diagnosis candidates
            additional_symptoms = set()
            for diag in preliminary_diagnoses[:2]:  # Top 2 candidates
                for disease in self.engine.diseases:
                    if disease['name'] == diag.disease_name:
                        additional_symptoms.update(disease['required'])
                        additional_symptoms.update(disease['optional'])
                        break

            # Ask about missing symptoms from top candidates
            missing_symptoms = [s for s in additional_symptoms if s not in self.asked_symptoms][:5]

            for symptom in missing_symptoms:
                question = self._ask_symptom_question(symptom)

                while True:
                    print(f"\\n❓ {question}")
                    response = input("Your answer (yes/no): ").strip().lower()

                    if response == 'quit':
                        print("\\n👋 Thank you. Ending assessment...")
                        return self.user_responses

                    if response in ['yes', 'y']:
                        intensity = self._get_intensity_clarification(symptom)
                        self.user_responses[symptom] = intensity
                        self.asked_symptoms.add(symptom)
                        break
                    elif response in ['no', 'n']:
                        self.user_responses[symptom] = 'no'
                        self.asked_symptoms.add(symptom)
                        break
                    else:
                        print("❌ Please answer 'yes' or 'no'")

        print("\\n✅ **Symptom assessment completed!**")
        print(f"📊 Total symptoms assessed: {len(self.asked_symptoms)}")

        return self.user_responses

    def get_conversation_summary(self) -> str:
        """Get summary of the conversation"""
        positive_symptoms = [s.replace('_', ' ').title()
                           for s, intensity in self.user_responses.items()
                           if intensity != 'no']

        if positive_symptoms:
            return f"🔍 **Reported symptoms:** {', '.join(positive_symptoms)}"
        else:
            return "ℹ️  **No significant symptoms reported**"

    def reset_conversation(self):
        """Reset the conversation state"""
        self.user_responses = {}
        self.conversation_history = []
        self.asked_symptoms = set()
