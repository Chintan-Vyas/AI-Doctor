import re

# ---------------------------
# Emergency keyword patterns
# ---------------------------
HIGH_RISK_PATTERNS = [
    r"chest pain",
    r"shortness of breath",
    r"difficulty breathing",
    r"unconscious",
    r"severe bleeding",
    r"blood vomiting",
    r"stroke",
    r"seizure",
    r"heart attack",
    r"loss of vision",
    r"suicidal",
    r"can't breathe",
]

MODERATE_RISK_PATTERNS = [
    r"high fever",
    r"persistent pain",
    r"vomiting",
    r"dizziness",
    r"fainting",
    r"infection",
    r"swelling",
    r"severe headache",
]


def assess_medical_risk(text: str) -> dict:
    """
    Analyze text and return risk level and guidance.
    This function is SAFE and non-diagnostic.
    """
    content = text.lower()

    for pattern in HIGH_RISK_PATTERNS:
        if re.search(pattern, content):
            return {
                "level": "HIGH",
                "message": (
                    "⚠️ This may be a medical emergency. "
                    "Please seek immediate medical attention or contact emergency services."
                )
            }

    for pattern in MODERATE_RISK_PATTERNS:
        if re.search(pattern, content):
            return {
                "level": "MODERATE",
                "message": (
                    "⚠️ This condition may require prompt medical evaluation. "
                    "Consider consulting a healthcare professional soon."
                )
            }

    return {
        "level": "LOW",
        "message": "No urgent warning signs detected based on the information provided."
    }
