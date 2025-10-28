# model.py
import numpy as np

# Expanded symptom list (you can expand further)
symptom_list = [
    "fever","cough","headache","fatigue","nausea","vomiting","diarrhea","rash",
    "sore throat","shortness of breath","chills","sweating","joint pain","body ache",
    "loss of taste","loss of smell","abdominal pain","chest pain","dizziness","blurred vision",
    "runny nose","congestion","sneezing","wheezing","night sweats","weight loss",
    "increased thirst","frequent urination","burning sensation","itching","swelling",
    "muscle pain","back pain","neck pain","ear pain","eye pain","sensitivity to light",
    "confusion","memory loss","tremors","seizures","mood changes","anxiety","depression",
    "sleep problems","appetite loss","constipation","blood in urine","blood in stool"
]

# Expanded disease list
disease_list = [
    "Common Cold","Flu","Malaria","Dengue","Typhoid","Gastroenteritis",
    "Migraine","Food Poisoning","Asthma","Bronchitis","Pneumonia","Chickenpox",
    "COVID-19","Urinary Tract Infection","Allergic Reaction","Hypertension-related symptoms",
    "Diabetes","Heart Disease","Kidney Stones","Liver Disease","Thyroid Disorder",
    "Arthritis","Epilepsy","Depression","Anxiety","Sleep Disorder","Skin Infection",
    "Eye Infection","Ear Infection","Sinusitis","Tuberculosis","Hepatitis"
]

# A simple rule-based "model" mapping for demonstration
def simple_model(symptoms):
    s = set([x.lower() for x in symptoms])
    
    # Critical conditions (highest priority)
    if {"fever","rash","joint pain"} <= s:
        return "Dengue"
    if {"loss of taste","loss of smell","fever"} <= s:
        return "COVID-19"
    if {"fever","chills","sweating","headache","body ache"} <= s:
        return "Malaria"
    if {"fever","cough","shortness of breath","chest pain"} <= s:
        return "Pneumonia"
    
    # Respiratory conditions
    if {"cough","shortness of breath","chest pain"} <= s:
        return "Asthma" if "wheezing" in s else "Bronchitis"
    if {"cough","fever","fatigue","night sweats"} <= s:
        return "Tuberculosis"
    
    # Gastrointestinal conditions
    if {"nausea","vomiting","diarrhea","abdominal pain"} <= s:
        return "Food Poisoning" if "fever" in s else "Gastroenteritis"
    if {"fever","abdominal pain","fatigue","headache"} <= s:
        return "Typhoid"
    
    # Neurological conditions
    if {"headache","dizziness","blurred vision"} <= s:
        return "Migraine"
    if {"fatigue","weight loss","increased thirst","frequent urination"} <= s:
        return "Diabetes"
    
    # Cardiovascular conditions
    if {"chest pain","shortness of breath","fatigue","dizziness"} <= s:
        return "Heart Disease"
    
    # Infectious diseases
    if {"fever","rash","fatigue","headache"} <= s:
        return "Chickenpox"
    if {"fever","fatigue","abdominal pain","nausea"} <= s:
        return "Hepatitis"
    
    # Common conditions
    if {"sore throat","cough","runny nose"} <= s:
        return "Common Cold"
    if {"fever","body ache","fatigue","headache"} <= s:
        return "Flu"
    
    # Urinary conditions
    if {"abdominal pain","frequent urination","burning sensation"} <= s:
        return "Urinary Tract Infection"
    
    # Allergic conditions
    if {"rash","itching","swelling"} <= s:
        return "Allergic Reaction"
    
    # Fallback to random selection from common diseases
    common_diseases = ["Common Cold", "Flu", "Migraine", "Gastroenteritis", "Asthma", "Bronchitis"]
    return np.random.choice(common_diseases)
