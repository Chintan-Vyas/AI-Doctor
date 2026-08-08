"""Application settings loaded from environment variables."""
from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv

# Load .env from project root or backend/
_BACKEND_DIR = Path(__file__).resolve().parents[2]
_PROJECT_ROOT = _BACKEND_DIR.parent
load_dotenv(_PROJECT_ROOT / ".env")
load_dotenv(_BACKEND_DIR / ".env")


class Settings:
    """Runtime configuration for AI-Doctor backend."""

    # Paths
    BACKEND_ROOT: Path = _BACKEND_DIR
    DATA_DIR: Path = Path(os.getenv("DATA_DIR", str(_BACKEND_DIR / "data")))
    UPLOADS_DIR: Path = DATA_DIR / "uploads"
    AUDIO_DIR: Path = DATA_DIR / "audio"
    TTS_DIR: Path = DATA_DIR / "tts"

    # Server
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "8000"))
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "info")

    # Ollama / LLM
    OLLAMA_HOST: str = os.getenv("OLLAMA_HOST", "http://127.0.0.1:11434")
    OLLAMA_MODEL: str = os.getenv("OLLAMA_MODEL", "llava:7b")
    OLLAMA_TIMEOUT: int = int(os.getenv("OLLAMA_TIMEOUT", "120"))

    # CORS — comma-separated origins, or * for all (dev only)
    CORS_ORIGINS: str = os.getenv(
        "CORS_ORIGINS",
        "http://localhost:8501,http://127.0.0.1:8501",
    )

    # Feature flags
    ENABLE_TTS: bool = os.getenv("ENABLE_TTS", "true").lower() in ("1", "true", "yes")
    WHISPER_MODEL: str = os.getenv("WHISPER_MODEL", "base")

    @property
    def cors_origin_list(self) -> list[str]:
        raw = self.CORS_ORIGINS.strip()
        if raw == "*":
            return ["*"]
        return [o.strip() for o in raw.split(",") if o.strip()]

    def ensure_data_dirs(self) -> None:
        for path in (self.UPLOADS_DIR, self.AUDIO_DIR, self.TTS_DIR):
            path.mkdir(parents=True, exist_ok=True)


@lru_cache
def get_settings() -> Settings:
    settings = Settings()
    settings.ensure_data_dirs()
    return settings
