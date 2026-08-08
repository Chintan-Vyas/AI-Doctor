from fastapi import APIRouter, UploadFile, File
import os
import ollama
import uuid
from app.core import UPLOADS_DIR

router = APIRouter()

@router.post("/vision")
async def vision(
    image: UploadFile = File(...),
    question: str = (
    "Analyze this image and respond in the following format:\n"
    "1. Visible Observations\n"
    "2. Possible Medical Significance\n"
    "3. Level of Concern (Low / Moderate / High)\n"
    "4. Recommended Next Steps"
)

):
    os.makedirs(UPLOADS_DIR, exist_ok=True)

    file_ext = image.filename.split(".")[-1] if image.filename else "bin"
    file_name = f"{uuid.uuid4()}.{file_ext}"
    file_path = os.path.join(UPLOADS_DIR, file_name)

    with open(file_path, "wb") as f:
        f.write(await image.read())

    system_prompt = (
    "You are an expert AI medical assistant trained to analyze medical images. "
    "Carefully and thoroughly describe ONLY what is visibly present in the image "
    "using clear, precise medical terminology. "
    "Then explain what these visible findings MAY indicate in general medical terms, "
    "without naming a definitive disease or diagnosis. "
    "Highlight any visible signs that could be concerning or require medical attention. "
    "Provide clear guidance on whether the situation appears mild, moderate, or potentially serious, "
    "and explain what actions the person should consider next. "
    "Do NOT confirm a diagnosis and do NOT prescribe medications. "
    "Always advise consulting a qualified healthcare professional."
)


    response = ollama.chat(
        model="llava:7b",
        messages=[
            {"role": "system", "content": system_prompt},
            {
                "role": "user",
                "content": question,
                "images": [file_path]
            }
        ]
    )

    return {
        "reply": response.get("message", {}).get("content", "") if isinstance(response, dict) else (response.message.content or ""),
        "image_id": file_name
    }


