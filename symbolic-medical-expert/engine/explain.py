"""
Medical Explanation Module - Tra        # Header with severity and category ind        # Scoring breakdown
        breakdown = diagnosis.score_breakdown
        lines.append("\n[SCORING BREAKDOWN]")
        lines.append(f"   • Required symptoms score: {breakdown['required_score']:.2f}")
        lines.append(f"   • Optional symptoms score: {breakdown['optional_score']:.2f}")
        if breakdown['exclusion_penalty'] > 0:
            lines.append(f"   • Exclusion penalty: -{breakdown['exclusion_penalty']:.2f}")
        if breakdown['red_flag_boost'] > 0:
            lines.append(f"   • Red flag boost: +{breakdown['red_flag_boost']:.2f}")
        lines.append(f"   • Prior probability: {breakdown['prior_probability']:.2f}")

        # Medical advice
        lines.append(f"\n[MEDICAL RECOMMENDATION]")
        lines.append(f"   {diagnosis.advice}")

        return "\\n".join(lines) severity_indicator = self.severity_indicators.get(diagnosis.severity, '[UNKNOWN]')
        category_indicator = self.category_indicators.get(diagnosis.category, '[UNKNOWN]')

        lines.append(f"\n{category_indicator} {diagnosis.disease_name} {severity_indicator}")
        lines.append(f"Confidence: {diagnosis.confidence_score:.1%}")
        lines.append(f"Severity: {diagnosis.severity.title()}")
        lines.append(f"Category: {diagnosis.category.title()}")
        lines.append("-" * 50)AI Reasoning
"""
from typing import List
from engine.inference import DiagnosisResult

class MedicalExplainer:
    """
    Provides detailed explanations for medical diagnoses
    Key feature of symbolic AI - transparent and interpretable reasoning
    """

    def __init__(self):
        self.severity_indicators = {
            'low': '[LOW]',
            'medium': '[MEDIUM]',
            'high': '[HIGH]',
            'critical': '[CRITICAL]'
        }

        self.category_indicators = {
            'respiratory': '[RESPIRATORY]',
            'cardiovascular': '[CARDIOVASCULAR]',
            'gastrointestinal': '[GASTROINTESTINAL]',
            'neurological': '[NEUROLOGICAL]',
            'infectious': '[INFECTIOUS]',
            'ENT': '[ENT]',
            'general': '[GENERAL]',
            'endocrine': '[ENDOCRINE]',
            'psychiatric': '[PSYCHIATRIC]',
            'urological': '[UROLOGICAL]'
        }

        # Add emoji mappings for enhanced formatting
        self.severity_emojis = {
            'low': '🟢',
            'medium': '🟡',
            'high': '🟠',
            'critical': '🔴'
        }

        self.category_emojis = {
            'respiratory': '🫁',
            'cardiovascular': '❤️',
            'gastrointestinal': '🍽️',
            'neurological': '🧠',
            'infectious': '🦠',
            'ENT': '👂',
            'general': '⚕️',
            'endocrine': '🔬',
            'psychiatric': '🧘',
            'urological': '💧'
        }

    def explain_diagnosis(self, diagnosis: DiagnosisResult) -> str:
        """Generate detailed explanation for a single diagnosis"""
        lines = []

        # Header with severity and category indicators
        severity_emoji = self.severity_emojis.get(diagnosis.severity, '⚕️')
        category_emoji = self.category_emojis.get(diagnosis.category, '🔍')

        lines.append(f"{category_emoji} **{diagnosis.disease_name}** {severity_emoji}")
        lines.append(f"📊 **Confidence:** {diagnosis.confidence_score:.1%}")
        lines.append(f"📈 **Severity:** {diagnosis.severity.title()}")
        lines.append(f"🏥 **Category:** {diagnosis.category.title()}")
        lines.append("-" * 50)

        # Evidence FOR the diagnosis
        if diagnosis.matched_required:
            lines.append("")
            lines.append("✅ REQUIRED SYMPTOMS PRESENT:")
            for symptom in diagnosis.matched_required:
                lines.append(f"   • {symptom.replace('_', ' ').title()}")

        if diagnosis.matched_optional:
            lines.append("")
            lines.append("➕ SUPPORTING SYMPTOMS:")
            for symptom in diagnosis.matched_optional:
                lines.append(f"   • {symptom.replace('_', ' ').title()}")

        # Evidence AGAINST the diagnosis
        if diagnosis.missing_required:
            lines.append("")
            lines.append("❌ MISSING REQUIRED SYMPTOMS:")
            for symptom in diagnosis.missing_required:
                lines.append(f"   • {symptom.replace('_', ' ').title()}")

        # Exclusion violations
        if diagnosis.exclusions_violated:
            lines.append("")
            lines.append("🚫 EXCLUSION CRITERIA VIOLATED:")
            for symptom in diagnosis.exclusions_violated:
                lines.append(f"   • {symptom.replace('_', ' ').title()}")

        # Red flags (urgent symptoms)
        if diagnosis.red_flags_present:
            lines.append("")
            lines.append("🚨 RED FLAGS - URGENT SYMPTOMS DETECTED:")
            for symptom in diagnosis.red_flags_present:
                lines.append(f"   • {symptom.replace('_', ' ').title()}")

        # Scoring breakdown
        breakdown = diagnosis.score_breakdown
        lines.append("")
        lines.append("📊 SCORING BREAKDOWN:")
        lines.append(f"   • Required symptoms score: {breakdown['required_score']:.2f}")
        lines.append(f"   • Optional symptoms score: {breakdown['optional_score']:.2f}")
        if breakdown.get('exclusion_penalty', 0) > 0:
            lines.append(f"   • Exclusion penalty: -{breakdown['exclusion_penalty']:.2f}")
        if breakdown.get('red_flag_boost', 0) > 0:
            lines.append(f"   • Red flag boost: +{breakdown['red_flag_boost']:.2f}")
        lines.append(f"   • Prior probability: {breakdown['prior_probability']:.2f}")

        # Medical advice
        lines.append("")
        lines.append("💊 MEDICAL RECOMMENDATION:")
        lines.append(f"   {diagnosis.advice}")

        return "\n".join(lines)

    def explain_reasoning_process(self, diagnoses: List[DiagnosisResult]) -> str:
        """Explain the overall AI reasoning process"""
        lines = []

        lines.append("")
        lines.append("🤖 SYMBOLIC AI REASONING PROCESS")
        lines.append("=" * 50)
        lines.append("This medical expert system uses Forward Chaining inference:")
        lines.append("")
        lines.append("1. 📋 Fact Collection: Gathered patient symptoms and intensities")
        lines.append("2. 🧠 Rule Application: Applied medical knowledge rules from database")
        lines.append("3. 🔢 Score Calculation: Computed confidence using multiple factors:")
        lines.append("   • Required symptom matching (weight: 1.0)")
        lines.append("   • Optional symptom support (weight: 0.6)")
        lines.append("   • Exclusion criteria penalties (-0.3)")
        lines.append("   • Red flag urgency boosts (+0.2)")
        lines.append("   • Disease prior probabilities (blend factor: 0.4)")
        lines.append("4. 📊 Confidence Ranking: Sorted diagnoses by calculated confidence")
        lines.append("5. 🎯 Result Filtering: Selected top candidates above threshold")

        if diagnoses:
            lines.append("")
            lines.append("📈 FINAL CONFIDENCE DISTRIBUTION:")
            for i, diag in enumerate(diagnoses, 1):
                severity_indicator = self.severity_indicators.get(
                    diag.severity, '[UNKNOWN]'
                )
                severity_emoji = self.severity_emojis.get(diag.severity, '⚕️')
                lines.append(
                    f"   {i}. {diag.disease_name}: "
                    f"{diag.confidence_score:.1%} {severity_emoji} {severity_indicator}"
                )

        lines.append("")
        lines.append("✨ TRANSPARENCY FEATURES:")
        lines.append("   • Every decision is traceable to specific rules")
        lines.append("   • All scoring factors are explicitly shown")
        lines.append("   • No 'black box' - full explainability")
        lines.append("   • Medical knowledge encoded as logical rules")

        return "\n".join(lines)

    def explain_symptom_analysis(self, user_responses: dict) -> str:
        """Explain the collected symptoms"""
        lines = []

        # Categorize symptoms by intensity
        severe_symptoms = [s for s, i in user_responses.items() if i == 'severe']
        moderate_symptoms = [s for s, i in user_responses.items() if i == 'moderate']
        mild_symptoms = [s for s, i in user_responses.items() if i == 'mild']
        present_symptoms = [s for s, i in user_responses.items() if i == 'yes']

        lines.append("🩺 SYMPTOM ANALYSIS SUMMARY")
        lines.append("=" * 40)

        if severe_symptoms:
            lines.append("")
            lines.append("🔴 SEVERE SYMPTOMS:")
            for symptom in severe_symptoms:
                lines.append(f"   • {symptom.replace('_', ' ').title()}")

        if moderate_symptoms:
            lines.append("")
            lines.append("🟡 MODERATE SYMPTOMS:")
            for symptom in moderate_symptoms:
                lines.append(f"   • {symptom.replace('_', ' ').title()}")

        if mild_symptoms:
            lines.append("")
            lines.append("🟢 MILD SYMPTOMS:")
            for symptom in mild_symptoms:
                lines.append(f"   • {symptom.replace('_', ' ').title()}")

        if present_symptoms:
            lines.append("")
            lines.append("✅ PRESENT SYMPTOMS:")
            for symptom in present_symptoms:
                lines.append(f"   • {symptom.replace('_', ' ').title()}")

        total_symptoms = len([s for s, i in user_responses.items() if i != 'no'])
        lines.append("")
        lines.append(f"📊 Total symptoms reported: {total_symptoms}")

        # Urgency assessment
        lines.append("")
        if severe_symptoms:
            lines.append("🚨 URGENCY ASSESSMENT: Severe symptoms detected")
            lines.append("   → Prompt medical attention recommended")
        elif moderate_symptoms:
            lines.append("⚠️ URGENCY ASSESSMENT: Moderate symptoms present")
            lines.append("   → Consider medical consultation")
        else:
            lines.append("ℹ️ URGENCY ASSESSMENT: Mild symptoms only")
            lines.append("   → Monitor and seek care if worsening")

        return "\n".join(lines)

    def generate_comprehensive_report(
        self, diagnoses: List[DiagnosisResult], user_responses: dict
    ) -> str:
        """Generate a complete diagnostic report"""
        lines = []

        # Header
        lines.append("🏥 MEDICAL EXPERT SYSTEM - DIAGNOSTIC REPORT")
        lines.append("=" * 60)
        lines.append("Generated by Symbolic AI Medical Expert System")
        lines.append("⚠️ IMPORTANT: This is an educational AI system only")
        lines.append("")

        # Symptom analysis
        lines.append(self.explain_symptom_analysis(user_responses))
        lines.append("")

        if not diagnoses:
            lines.append("❌ NO SIGNIFICANT DIAGNOSES IDENTIFIED")
            lines.append("")
            lines.append("💡 RECOMMENDATION:")
            lines.append("   Consider comprehensive medical evaluation by healthcare professional")
            lines.append("")
            return "\n".join(lines)

        # Primary diagnosis
        primary = diagnoses[0]
        lines.append("🎯 PRIMARY DIAGNOSIS CANDIDATE")
        lines.append("=" * 35)
        lines.append(self.explain_diagnosis(primary))

        # Differential diagnoses
        if len(diagnoses) > 1:
            lines.append("")
            lines.append("🔍 DIFFERENTIAL DIAGNOSES")
            lines.append("=" * 28)

            for i, diag in enumerate(diagnoses[1:], 2):
                severity_indicator = self.severity_indicators.get(
                    diag.severity, '[UNKNOWN]'
                )
                severity_emoji = self.severity_emojis.get(diag.severity, '⚕️')
                lines.append("")
                lines.append(
                    f"{i}. {diag.disease_name} ({diag.confidence_score:.1%}) "
                    f"{severity_emoji} {severity_indicator}"
                )
                lines.append(f"   🏷️ Category: {diag.category} | Severity: {diag.severity}")
                lines.append(f"   💊 Advice: {diag.advice}")

        # Reasoning explanation
        lines.append("")
        lines.append(self.explain_reasoning_process(diagnoses))

        # Important disclaimers
        lines.append("")
        lines.append("⚠️ CRITICAL DISCLAIMERS")
        lines.append("=" * 30)
        lines.append("🔸 This AI system is for EDUCATIONAL purposes only")
        lines.append("🔸 NOT a substitute for professional medical diagnosis")
        lines.append("🔸 Always consult qualified healthcare providers")
        lines.append("🔸 Seek immediate emergency care for severe symptoms")
        lines.append("🔸 Do not delay medical treatment based on AI suggestions")

        return "\n".join(lines)
