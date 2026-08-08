"""Shared Ollama LLM client."""
from __future__ import annotations

from typing import Any

import ollama

from app.core.config import get_settings


def get_ollama_client() -> ollama.Client:
    settings = get_settings()
    return ollama.Client(host=settings.OLLAMA_HOST)


def chat(messages: list[dict[str, Any]], model: str | None = None, **kwargs: Any):
    """Call Ollama chat with configured host/model."""
    settings = get_settings()
    client = get_ollama_client()
    return client.chat(
        model=model or settings.OLLAMA_MODEL,
        messages=messages,
        **kwargs,
    )


def extract_content(response: Any) -> str:
    """Normalize ollama chat response to text content."""
    if isinstance(response, dict):
        return (response.get("message") or {}).get("content") or ""
    message = getattr(response, "message", None)
    return (getattr(message, "content", None) or "") if message else ""
