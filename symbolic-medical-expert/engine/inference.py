"""
Medical Inference Engine - Advanced Symbolic AI Reasoning
"""
import json
from typing import Dict, List, Tuple, Any
from dataclasses import dataclass

@dataclass
class DiagnosisResult:
    """Represents a diagnosis with detailed scoring breakdown"""
    disease_name: str
    category: str
    confidence_score: float
    severity: str
    advice: str
    matched_required: List[str]
    matched_optional: List[str]
    missing_required: List[str]
    red_flags_present: List[str]
    exclusions_violated: List[str]
    score_breakdown: Dict[str, float]

class MedicalInferenceEngine:
    """
    Advanced symbolic AI inference engine for medical diagnosis
    Uses forward chaining with certainty factors and heuristic scoring
    """

    def __init__(self, knowledge_base_path: str):
        """Initialize the inference engine with knowledge base"""
        self.kb_path = knowledge_base_path
        self.diseases = self._load_knowledge_base()
        self.symptom_weights = {
            'no': 0.0,
            'mild': 0.3,
            'moderate': 0.6,
            'severe': 0.9,
            'yes': 1.0
        }

        # Scoring parameters
        self.required_weight = 1.0
        self.optional_weight = 0.6
        self.exclusion_penalty = 0.3
        self.red_flag_boost = 0.2
        self.prior_blend_factor = 0.4

    def _load_knowledge_base(self) -> List[Dict]:
        """Load disease knowledge base from JSON file"""
        try:
            with open(self.kb_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('diseases', [])
        except FileNotFoundError:
            raise FileNotFoundError(f"Knowledge base file not found: {self.kb_path}")
        except json.JSONDecodeError:
            raise ValueError(f"Invalid JSON format in knowledge base: {self.kb_path}")

    def _calculate_symptom_score(self, symptoms: List[str], user_responses: Dict[str, str], weight: float) -> Tuple[float, List[str], List[str]]:
        """Calculate score for a list of symptoms"""
        matched = []
        missing = []
        total_score = 0.0

        for symptom in symptoms:
            response = user_responses.get(symptom, 'no')
            if response != 'no':
                symptom_weight = self.symptom_weights.get(response, 0)
                total_score += symptom_weight * weight
                matched.append(symptom)
            else:
                missing.append(symptom)

        # Normalize by number of symptoms
        if len(symptoms) > 0:
            total_score /= len(symptoms)

        return total_score, matched, missing

    def _check_exclusions(self, exclusions: List[str], user_responses: Dict[str, str]) -> Tuple[float, List[str]]:
        """Check for exclusion criteria violations"""
        violated = []
        penalty = 0.0

        for exclusion in exclusions:
            if user_responses.get(exclusion, 'no') != 'no':
                violated.append(exclusion)
                penalty += self.exclusion_penalty

        return penalty, violated

    def _check_red_flags(self, red_flags: List[str], user_responses: Dict[str, str]) -> Tuple[float, List[str]]:
        """Check for red flag symptoms (emergency indicators)"""
        present = []
        boost = 0.0

        for flag in red_flags:
            if user_responses.get(flag, 'no') != 'no':
                present.append(flag)
                # Red flags get higher boost for severe symptoms
                intensity = user_responses.get(flag, 'no')
                if intensity == 'severe':
                    boost += self.red_flag_boost * 1.5
                else:
                    boost += self.red_flag_boost

        return boost, present

    def diagnose(self, user_responses: Dict[str, str], top_k: int = 5) -> List[DiagnosisResult]:
        """
        Perform forward chaining inference to generate ranked diagnoses

        Args:
            user_responses: Dictionary of symptom -> intensity mappings
            top_k: Number of top diagnoses to return

        Returns:
            List of DiagnosisResult objects ranked by confidence
        """
        results = []

        for disease in self.diseases:
            # Calculate required symptoms score
            required_score, matched_req, missing_req = self._calculate_symptom_score(
                disease['required'], user_responses, self.required_weight
            )

            # Calculate optional symptoms score
            optional_score, matched_opt, missing_opt = self._calculate_symptom_score(
                disease['optional'], user_responses, self.optional_weight
            )

            # Check exclusions
            exclusion_penalty, violated_exclusions = self._check_exclusions(
                disease['exclusions'], user_responses
            )

            # Check red flags
            red_flag_boost, red_flags_present = self._check_red_flags(
                disease['red_flags'], user_responses
            )

            # Calculate base confidence score
            base_score = required_score + optional_score - exclusion_penalty + red_flag_boost

            # Blend with prior probability
            prior_prob = disease.get('prior', 0.1)
            final_confidence = (1 - self.prior_blend_factor) * base_score + self.prior_blend_factor * prior_prob

            # Ensure confidence is between 0 and 1
            final_confidence = max(0.0, min(1.0, final_confidence))

            # Only include diseases with reasonable evidence
            if final_confidence > 0.1 or len(matched_req) > 0:
                score_breakdown = {
                    'required_score': required_score,
                    'optional_score': optional_score,
                    'exclusion_penalty': exclusion_penalty,
                    'red_flag_boost': red_flag_boost,
                    'prior_probability': prior_prob,
                    'final_confidence': final_confidence
                }

                result = DiagnosisResult(
                    disease_name=disease['name'],
                    category=disease['category'],
                    confidence_score=final_confidence,
                    severity=disease['severity'],
                    advice=disease['advice'],
                    matched_required=matched_req,
                    matched_optional=matched_opt,
                    missing_required=missing_req,
                    red_flags_present=red_flags_present,
                    exclusions_violated=violated_exclusions,
                    score_breakdown=score_breakdown
                )

                results.append(result)

        # Sort by confidence score (descending)
        results.sort(key=lambda x: x.confidence_score, reverse=True)

        return results[:top_k]

    def get_all_symptoms(self) -> List[str]:
        """Get all unique symptoms from the knowledge base"""
        symptoms = set()
        for disease in self.diseases:
            symptoms.update(disease['required'])
            symptoms.update(disease['optional'])
            symptoms.update(disease['exclusions'])
            symptoms.update(disease['red_flags'])

        return sorted(list(symptoms))

    def get_disease_categories(self) -> Dict[str, List[str]]:
        """Get diseases grouped by category"""
        categories = {}
        for disease in self.diseases:
            category = disease['category']
            if category not in categories:
                categories[category] = []
            categories[category].append(disease['name'])

        return categories

    def get_statistics(self) -> Dict[str, Any]:
        """Get knowledge base statistics"""
        categories = self.get_disease_categories()
        severity_counts = {}

        for disease in self.diseases:
            severity = disease['severity']
            severity_counts[severity] = severity_counts.get(severity, 0) + 1

        return {
            'total_diseases': len(self.diseases),
            'total_symptoms': len(self.get_all_symptoms()),
            'categories': len(categories),
            'category_breakdown': {cat: len(diseases) for cat, diseases in categories.items()},
            'severity_distribution': severity_counts
        }
