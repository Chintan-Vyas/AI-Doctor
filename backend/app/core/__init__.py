"""Core config and shared logic."""
from app.core.config import get_settings

_settings = get_settings()

BACKEND_ROOT = str(_settings.BACKEND_ROOT)
UPLOADS_DIR = str(_settings.UPLOADS_DIR)
AUDIO_DIR = str(_settings.AUDIO_DIR)
TTS_DIR = str(_settings.TTS_DIR)
