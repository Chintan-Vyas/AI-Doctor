import os
import uuid
import shutil
import base64
from fastapi import APIRouter, UploadFile, File, Form, HTTPException

try:
    import whisper
except Exception:  # pragma: no cover - optional dependency for deployment
    whisper = None

from app.core.memory import add_message, build_prompt_with_memory
from app.core.medical_guard import assess_medical_risk
from app.core import UPLOADS_DIR, AUDIO_DIR
from app.core.config import get_settings
from app.core.llm import chat, extract_content

# ---------------------------
# Router
# ---------------------------
router = APIRouter(prefix="/consult", tags=["Consult"])

# ---------------------------
# Load Whisper lazily (on first use)
# ---------------------------
stt_model = None


def get_stt_model():
    global stt_model
    if whisper is None:
        raise RuntimeError("Whisper is not installed in this deployment")
    if stt_model is None:
        stt_model = whisper.load_model(get_settings().WHISPER_MODEL)
    return stt_model


@router.post("/")
async def consult(
    session_id: str = Form(...),
    text: str | None = Form(None),
    image: UploadFile | None = File(None),
    audio: UploadFile | None = File(None),
    speak: bool = Form(False),
):
    """
    Unified medical consultation endpoint.
    Accepts text, image, audio (any combination).
    """

    os.makedirs(UPLOADS_DIR, exist_ok=True)
    os.makedirs(AUDIO_DIR, exist_ok=True)

    user_inputs = []

    # ---------------------------
    # 1. Audio → Text
    # ---------------------------
    if audio:
        if not shutil.which("ffmpeg"):
            raise HTTPException(
                status_code=503,
                detail="FFmpeg not found. Please install and add to PATH."
            )

        audio_ext = audio.filename.split(".")[-1]
        audio_path = os.path.join(AUDIO_DIR, f"{uuid.uuid4()}.{audio_ext}")

        with open(audio_path, "wb") as f:
            f.write(await audio.read())

        try:
            result = get_stt_model().transcribe(audio_path)
        except Exception as exc:
            raise HTTPException(status_code=503, detail=f"Audio transcription unavailable: {exc}") from exc

        audio_text = result.get("text", "").strip()
        os.remove(audio_path)

        if audio_text:
            user_inputs.append(f"Spoken symptoms: {audio_text}")

    # ---------------------------
    # 2. Text input
    # ---------------------------
    if text:
        user_inputs.append(f"User description: {text}")

    if not user_inputs and not image:
        raise HTTPException(
            status_code=400,
            detail="At least one input (text, audio, or image) is required."
        )

    combined_text = "\n".join(user_inputs)

    # Store user message in memory
    add_message(session_id, "user", combined_text)

    # ---------------------------
    # 3. System prompt
    # ---------------------------
    system_prompt = (
        "You are an AI medical assistant. "
        "Analyze all provided information carefully. "
        "Describe visible findings if an image is provided. "
        "Provide general medical information only. "
        "Do NOT diagnose or prescribe. "
        "Always recommend consulting a qualified doctor."
    )

    messages = build_prompt_with_memory(session_id, system_prompt)

    # ---------------------------
    # 4. Vision handling
    # ---------------------------
    if image:
        img_ext = image.filename.split(".")[-1]
        img_path = os.path.join(UPLOADS_DIR, f"{uuid.uuid4()}.{img_ext}")

        img_data = await image.read()
        with open(img_path, "wb") as f:
            f.write(img_data)

        # Encode image to base64 for ollama
        img_base64 = base64.b64encode(img_data).decode("utf-8")

        messages.append({
            "role": "user",
            "content": combined_text or "Analyze the medical image.",
            "images": [img_base64]
        })
    else:
        messages.append({
            "role": "user",
            "content": combined_text
        })

    # ---------------------------
    # 5. LLM Call
    # ---------------------------
    response = chat(messages=messages)
    analysis = extract_content(response)

    add_message(session_id, "assistant", analysis)

    # ---------------------------
    # 6. Medical Risk Assessment
    # ---------------------------
    risk = assess_medical_risk(combined_text + " " + analysis)

    # ---------------------------
    # 7. Optional Voice Output
    # ---------------------------
    audio_reply = None
    if speak:
        try:
            from app.core.tts_engine import generate_voice
            audio_reply = generate_voice(analysis)
        except Exception:
            audio_reply = None

    return {
        "analysis": analysis,
        "risk_level": risk["level"],
        "safety_notice": risk["message"],
        "audio_reply": audio_reply
    }
