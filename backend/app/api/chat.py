from fastapi import APIRouter
from pydantic import BaseModel
import ollama

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

@router.post("/chat")
def chat(req: ChatRequest):
    system_prompt = (
        "You are an AI medical assistant. "
        "You provide general medical information only. "
        "You do not diagnose or prescribe. "
        "Always recommend consulting a qualified doctor."
    )

    response = ollama.chat(
        model="llava:7b",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": req.message}
        ]
    )

    return {"reply": response.get("message", {}).get("content", "") if isinstance(response, dict) else (response.message.content or "")}
