"""Optional text-to-speech engine (disabled safely when unavailable)."""
from __future__ import annotations

import os
import uuid
from typing import Generator, Optional

from app.core.config import get_settings

_engine = None
_engine_error: Optional[str] = None


def _get_engine():
    """Lazy-init pyttsx3 so Linux/cloud can start without TTS."""
    global _engine, _engine_error
    settings = get_settings()
    if not settings.ENABLE_TTS:
        raise RuntimeError("TTS is disabled (ENABLE_TTS=false)")
    if _engine_error:
        raise RuntimeError(_engine_error)
    if _engine is not None:
        return _engine
    try:
        import pyttsx3

        settings.TTS_DIR.mkdir(parents=True, exist_ok=True)
        engine = pyttsx3.init()
        engine.setProperty("rate", 150)
        engine.setProperty("volume", 0.95)
        try:
            voices = engine.getProperty("voices")
            if voices:
                engine.setProperty("voice", voices[0].id)
        except Exception as e:
            print(f"Warning: Could not set voice properties: {e}")
        _engine = engine
        return _engine
    except Exception as e:
        _engine_error = f"TTS unavailable: {e}"
        raise RuntimeError(_engine_error)


def generate_voice(text: str, rate: int = 150, volume: float = 0.95) -> str:
    """Generate speech from text and save to file. Returns absolute path."""
    if not text or not text.strip():
        raise ValueError("Text input cannot be empty")

    settings = get_settings()
    settings.TTS_DIR.mkdir(parents=True, exist_ok=True)
    engine = _get_engine()

    file_name = f"{uuid.uuid4()}.wav"
    output_path = str(settings.TTS_DIR / file_name)

    engine.setProperty("rate", max(75, min(300, rate)))
    engine.setProperty("volume", max(0.0, min(1.0, volume)))
    engine.save_to_file(text, output_path)
    engine.runAndWait()

    if os.path.exists(output_path) and os.path.getsize(output_path) > 0:
        return output_path
    raise RuntimeError("Audio file generation failed or file is empty")


def generate_voice_chunked(text: str, chunk_size: int = 100) -> Generator[bytes, None, None]:
    """Generate speech in chunks for streaming."""
    settings = get_settings()
    settings.TTS_DIR.mkdir(parents=True, exist_ok=True)
    engine = _get_engine()

    words = text.split()
    chunks: list[str] = []
    current_chunk: list[str] = []
    current_length = 0

    for word in words:
        if current_length + len(word) > chunk_size and current_chunk:
            chunks.append(" ".join(current_chunk))
            current_chunk = [word]
            current_length = len(word)
        else:
            current_chunk.append(word)
            current_length += len(word) + 1
    if current_chunk:
        chunks.append(" ".join(current_chunk))

    for i, chunk in enumerate(chunks):
        try:
            temp_file = str(settings.TTS_DIR / f"{uuid.uuid4()}.wav")
            engine.save_to_file(chunk, temp_file)
            engine.runAndWait()
            if os.path.exists(temp_file):
                with open(temp_file, "rb") as f:
                    yield f.read()
                try:
                    os.remove(temp_file)
                except OSError:
                    pass
        except Exception as e:
            print(f"Error generating chunk {i}: {e}")


def get_voice_info() -> dict:
    """Get current TTS engine configuration."""
    settings = get_settings()
    if not settings.ENABLE_TTS:
        return {"enabled": False, "engine": None}
    try:
        engine = _get_engine()
        return {
            "enabled": True,
            "engine": "pyttsx3",
            "rate": engine.getProperty("rate"),
            "volume": engine.getProperty("volume"),
            "voices_available": len(engine.getProperty("voices") or []),
        }
    except Exception as e:
        return {"enabled": False, "error": str(e)}
