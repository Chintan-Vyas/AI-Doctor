from fastapi import APIRouter
from pydantic import BaseModel

from app.core.llm import chat, extract_content

router = APIRouter(tags=["Chat"])


class ChatRequest(BaseModel):
    message: str


@router.post("/chat")
def chat_endpoint(req: ChatRequest):
    system_prompt = (
        "You are an AI medical assistant. "
        "You provide general medical information only. "
        "You do not diagnose or prescribe. "
        "Always recommend consulting a qualified doctor."
    )

    response = chat(
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": req.message},
        ]
    )

    return {"reply": extract_content(response)}
