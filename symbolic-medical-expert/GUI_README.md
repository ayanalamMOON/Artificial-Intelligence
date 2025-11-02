# Medical Expert System - GUI Application

🏥 **Symbolic AI-based Medical Diagnosis with Graphical User Interface**

## Overview

This is a comprehensive GUI-based Medical Expert System built using Symbolic AI techniques. The application provides an intuitive graphical interface for medical diagnosis, making it easy to select symptoms, receive diagnoses, and understand the reasoning process.

## Features

### 🩺 **Professional Medical Interface**
- Modern, user-friendly GUI built with tkinter
- Organized symptom selection by medical categories
- Intuitive intensity levels (None, Mild, Moderate, Severe, Yes)
- Real-time symptom tracking and validation

### 🧠 **Advanced Symbolic AI**
- Forward chaining inference engine
- Confidence scoring with uncertainty handling
- Rule-based reasoning with 25+ medical conditions
- Transparent, explainable AI decisions

### 📊 **Comprehensive Reporting**
- Detailed diagnosis reports with explanations
- Confidence scores for each potential condition
- Reasoning process explanation
- Severity assessment and urgency alerts

### 💾 **Data Management**
- Save and load symptom assessments
- Export diagnosis reports to text files
- Session history tracking
- Clear and intuitive file operations

## Getting Started

### Prerequisites
- Python 3.7 or later
- All required system modules (engine, dialogue, utils, data)
- Knowledge base file (diseases.json)

### Installation & Launch

#### Method 1: Windows Batch File (Recommended for Windows)
1. Navigate to the application directory
2. Double-click `start_gui.bat`
3. The application will launch automatically

#### Method 2: Python Launcher
1. Open terminal/command prompt
2. Navigate to the application directory:
   ```bash
   cd "path/to/symbolic-medical-expert"
   ```
3. Run the launcher:
   ```bash
   python launch_gui.py
   ```

#### Method 3: Direct Launch
```bash
python medical_gui.py
```

## User Guide

### 🩺 **Symptom Assessment Tab**

1. **Select Symptoms**
   - Browse symptoms organized by medical categories:
     - Respiratory (cough, shortness of breath, chest pain)
     - Fever & Systemic (fever, chills, fatigue, body pain)
     - Gastrointestinal (nausea, vomiting, diarrhea)
     - Neurological (headache, dizziness, confusion)
     - Throat & Nose (sore throat, runny nose, congestion)
     - Skin (rash, itching, swelling)
     - Other symptoms

2. **Choose Intensity Levels**
   - **None**: Symptom not present
   - **Mild**: Slight discomfort, barely noticeable
   - **Moderate**: Noticeable discomfort affecting daily activities
   - **Severe**: Significant discomfort, major impact on activities
   - **Yes**: Symptom is definitely present (binary choice)

3. **Get Diagnosis**
   - Click "🔍 Get Diagnosis" button
   - System analyzes symptoms using AI reasoning
   - Results appear in the Diagnosis Results tab

### 📊 **Diagnosis Results Tab**

- **Primary Diagnosis**: Most likely condition with confidence score
- **Differential Diagnoses**: Alternative possibilities ranked by likelihood
- **Detailed Analysis**: Explanation of symptom matching
- **Reasoning Process**: Step-by-step AI decision explanation
- **Severity Assessment**: Urgency level and recommendations
- **Medical Advice**: General guidance (educational purposes only)

### ℹ️ **System Information Tab**

- System overview and technical details
- Knowledge base statistics
- How the AI reasoning works
- Important disclaimers and usage guidelines

### 💾 **File Operations**

- **Save Report**: Export diagnosis results to text file
- **Clear Results**: Reset the results display
- **Status Bar**: Shows system status and statistics

## Understanding the AI System

### 🧠 **Symbolic AI Approach**
- Uses explicit medical knowledge rules
- No machine learning or neural networks
- Completely transparent and explainable
- Based on medical expertise and literature

### 🔍 **Inference Process**
1. **Symptom Collection**: Gathers user input
2. **Knowledge Matching**: Compares against disease profiles
3. **Confidence Calculation**: Scores each possible condition
4. **Ranking**: Orders diagnoses by likelihood
5. **Explanation**: Provides detailed reasoning

### 📈 **Confidence Scoring**
- **Required Symptoms**: High weight (1.0) - must be present
- **Optional Symptoms**: Medium weight (0.6) - supporting evidence
- **Exclusion Criteria**: Penalty (-0.3) - rules out conditions
- **Red Flags**: Boost (+0.2) - urgent symptoms
- **Prior Probability**: Disease prevalence factor

## Medical Categories Covered

### 🫁 **Respiratory Conditions**
- Pneumonia, Bronchitis, Asthma
- Common Cold, Flu
- Various breathing difficulties

### ❤️ **Cardiovascular**
- Heart Attack (critical emergency detection)
- Hypertension
- Cardiovascular symptoms

### 🧠 **Neurological**
- Migraine, Tension Headache
- Stroke (emergency detection)
- Various neurological symptoms

### 🦠 **Infectious Diseases**
- Dengue, Malaria, Typhoid
- Viral infections, bacterial infections
- Fever-related conditions

### 🫃 **Gastrointestinal**
- Food poisoning, Gastroenteritis
- Peptic ulcer, digestive issues
- Abdominal pain conditions

### 👂 **ENT Conditions**
- Sinusitis, Allergic Rhinitis
- Strep Throat, ear/nose/throat issues
- Upper respiratory conditions

## Safety Features

### 🚨 **Emergency Detection**
- Identifies critical conditions requiring immediate care
- Red flag symptoms trigger urgent alerts
- Clear severity classifications (Low, Medium, High, Critical)

### ⚠️ **Disclaimers & Warnings**
- Prominent educational purpose warnings
- Clear "not medical advice" statements
- Encourages professional consultation
- Emergency service recommendations for critical cases

## Technical Specifications

### 🏗️ **Architecture**
- **GUI Framework**: Python tkinter with custom styling
- **Backend**: Modular symbolic AI system
- **Knowledge Base**: JSON-formatted medical rules
- **Inference Engine**: Forward chaining with confidence scoring
- **Explanation System**: Transparent reasoning module

### 📁 **File Structure**
```
symbolic-medical-expert/
├── medical_gui.py          # Main GUI application
├── launch_gui.py          # Application launcher
├── start_gui.bat          # Windows batch launcher
├── app.py                 # CLI version (original)
├── data/
│   └── diseases.json      # Medical knowledge base
├── engine/
│   ├── inference.py       # AI inference engine
│   └── explain.py         # Explanation module
├── dialogue/
│   └── manager.py         # Dialogue management
└── utils/
    └── helpers.py         # Utility functions
```

### 💻 **System Requirements**
- **Operating System**: Windows, macOS, Linux
- **Python**: 3.7 or later
- **RAM**: 512MB minimum
- **Storage**: 50MB
- **Display**: 1024x768 minimum resolution

## Educational Value

This system demonstrates:
- **Classical AI Techniques**: Rule-based reasoning, knowledge representation
- **Expert Systems**: Medical decision support architecture
- **Symbolic AI**: Transparent, interpretable artificial intelligence
- **GUI Development**: Professional medical interface design
- **Software Engineering**: Modular, scalable system architecture

## Important Disclaimers

⚠️ **EDUCATIONAL PURPOSE ONLY**
- This system is designed for learning about AI and expert systems
- NOT intended for actual medical diagnosis or healthcare decisions
- Always consult qualified healthcare professionals for medical concerns
- In medical emergencies, contact emergency services immediately

⚖️ **Legal Notice**
- No warranty or guarantee provided
- User assumes all risks
- Not a substitute for professional medical advice
- Educational demonstration only

## Support & Development

**Student**: Ayan
**Course**: Artificial Intelligence
**Institution**: Academic Project
**Date**: September 2025

**System Type**: Symbolic AI Medical Expert System
**Purpose**: Educational demonstration of AI reasoning techniques
**Technology**: Python, tkinter, rule-based AI, forward chaining

---

## Quick Start Guide

1. **Launch**: Double-click `start_gui.bat` (Windows) or run `python launch_gui.py`
2. **Select Symptoms**: Choose symptoms and intensities in the Assessment tab
3. **Get Diagnosis**: Click the diagnosis button to analyze symptoms
4. **Review Results**: Check the detailed results and explanations
5. **Save Report**: Export your results if needed

**Remember**: This is an educational tool demonstrating Symbolic AI concepts. Always seek professional medical advice for health concerns.

🏥 **Welcome to the Medical Expert System - Where AI meets Healthcare Education!**
