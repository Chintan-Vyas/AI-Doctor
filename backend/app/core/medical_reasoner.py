import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llava:7b"

SYSTEM_PROMPT = """
You are an AI medical assistant.
You are NOT a doctor.
Analyze the patient's symptoms and:
1. Describe what might be happening
2. Mention common possible causes
3. Suggest basic home care
4. Clearly say when to see a doctor
Be careful, calm, and supportive.
"""

def analyze_symptoms(symptoms: str) -> str:
    payload = {
        "model": MODEL,
        "prompt": SYSTEM_PROMPT + "\nPatient says: " + symptoms,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload, timeout=120)
    response.raise_for_status()

    return response.json()["response"]
