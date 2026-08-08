from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.consult import router as consult_router
from app.api.vision import router as vision_router
from app.api.voice import router as voice_router
from app.api.stream import router as stream_router
from app.api.chat import router as chat_router
from app.core.config import get_settings
from app.core.llm import get_ollama_client

settings = get_settings()

app = FastAPI(
    title="AI Doctor Backend",
    description="Multimodal medical consultation API",
    version="1.0.0",
)

origins = settings.cors_origin_list
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=(origins != ["*"]),
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"status": "AI Doctor Backend is running", "version": "1.0.0"}


@app.get("/health")
def health():
    """Liveness probe — process is up."""
    return {"status": "ok"}


@app.get("/ready")
def ready():
    """Readiness probe — Ollama reachable."""
    try:
        client = get_ollama_client()
        client.list()
        return {
            "status": "ready",
            "ollama_host": settings.OLLAMA_HOST,
            "model": settings.OLLAMA_MODEL,
        }
    except Exception as e:
        return {
            "status": "degraded",
            "ollama_host": settings.OLLAMA_HOST,
            "error": str(e),
        }


app.include_router(consult_router)
app.include_router(chat_router)
app.include_router(stream_router)
app.include_router(vision_router)
app.include_router(voice_router)
