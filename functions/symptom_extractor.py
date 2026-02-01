# import re

# def extract_symptoms(text: str) -> list[str]:
#     symptoms = re.findall(r"\b(headache|fever|nausea|fatigue|pain)\b", text.lower())
#     return list(set(symptoms))

import os
from openai import OpenAI
import re
from dotenv import load_dotenv

load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def extract_symptoms(text: str) -> list[str]:
    """
    Extract symptoms from natural language text using LLM.
    Falls back to regex if LLM fails.
    """
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",  # Cost-effective model
            messages=[
                {
                    "role": "system",
                    "content": """You are a medical symptom extractor. Extract all symptoms from the patient's description.
                    Return ONLY a comma-separated list of symptoms in lowercase.
                    Do not include explanations or additional text.
                    Examples: fever, headache, cough, fatigue"""
                },
                {
                    "role": "user",
                    "content": f"Extract symptoms from: {text}"
                }
            ],
            temperature=0.3,
            max_tokens=150
        )
        
        symptoms_text = response.choices[0].message.content.strip()
        symptoms = [s.strip() for s in symptoms_text.split(",") if s.strip()]
        
        return list(set(symptoms)) if symptoms else _fallback_extraction(text)
    
    except Exception as e:
        print(f"LLM extraction failed: {e}. Using fallback method.")
        return _fallback_extraction(text)

def _fallback_extraction(text: str) -> list[str]:
    """Fallback regex-based extraction"""
    common_symptoms = [
        "headache", "fever", "nausea", "fatigue", "pain", "cough", 
        "dizziness", "vomiting", "diarrhea", "chills", "sweating",
        "shortness of breath", "chest pain", "sore throat", "runny nose"
    ]
    
    pattern = r"\b(" + "|".join(common_symptoms) + r")\b"
    symptoms = re.findall(pattern, text.lower())
    return list(set(symptoms)) if symptoms else ["no symptoms extracted"]


