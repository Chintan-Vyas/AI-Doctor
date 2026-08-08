import os
import uuid
import shutil
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.core.medical_guard import assess_medical_risk
from app.core.memory import add_message, build_prompt_with_memory

try:
    import whisper
except Exception:  # pragma: no cover - optional dependency for deployment
    whisper = None

from app.core import AUDIO_DIR
from app.core.config import get_settings
from app.core.llm import chat, extract_content



# ---------------------------
# Router
# ---------------------------
router = APIRouter(prefix="/voice", tags=["Voice"])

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

# ---------------------------
# TTS setup (using core engine)
# ---------------------------
# TTS is now imported from app.core.tts_engine


# ---------------------------
# Voice Endpoint
# ---------------------------
@router.post("/")
async def voice(audio: UploadFile = File(...),
                 session_id: str = "default"):
    # Check FFmpeg
    if not shutil.which("ffmpeg"):
        raise HTTPException(
            status_code=503,
            detail="FFmpeg not found. Please install FFmpeg and add it to PATH."
        )

    os.makedirs(AUDIO_DIR, exist_ok=True)

    # Save uploaded audio
    ext = audio.filename.split(".")[-1]
    audio_name = f"{uuid.uuid4()}.{ext}"
    audio_path = os.path.join(AUDIO_DIR, audio_name)

    with open(audio_path, "wb") as f:
        f.write(await audio.read())

    # ---------------------------
    # Speech → Text
    # ---------------------------
    try:
        result = get_stt_model().transcribe(audio_path)
        transcript = result.get("text", "").strip()
        add_message(session_id, "user", transcript)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        try:
            os.remove(audio_path)
        except:
            pass

    if not transcript:
        raise HTTPException(status_code=400, detail="Could not transcribe audio")

    # ---------------------------
    # Medical AI Response
    # ---------------------------
    system_prompt = (
        "You are an AI medical assistant. "
        "You provide general medical information only. "
        "You do not diagnose or prescribe medication. "
        "Always advise consulting a qualified doctor."
    )

    messages = build_prompt_with_memory(session_id, system_prompt)

    llm_response = chat(messages=messages)
    analysis = extract_content(llm_response)
    add_message(session_id, "assistant", analysis)
    risk_assessment = assess_medical_risk(transcript)


    # ---------------------------
    # Text → Speech
    # ---------------------------
    audio_reply_path = None
    try:
        from app.core.tts_engine import generate_voice
        audio_reply_path = generate_voice(analysis)
    except Exception:
        audio_reply_path = None

    return {
        "transcript": transcript,
        "analysis": analysis,
        "risk_level": risk_assessment["level"],
        "safety_notice": risk_assessment["message"],
        "audio_reply": audio_reply_path
    }