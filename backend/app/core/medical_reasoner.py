import requests

from app.core.config import get_settings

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
    settings = get_settings()
    url = f"{settings.OLLAMA_HOST.rstrip('/')}/api/generate"
    payload = {
        "model": settings.OLLAMA_MODEL,
        "prompt": SYSTEM_PROMPT + "\nPatient says: " + symptoms,
        "stream": False,
    }

    response = requests.post(url, json=payload, timeout=settings.OLLAMA_TIMEOUT)
    response.raise_for_status()

    return response.json()["response"]
