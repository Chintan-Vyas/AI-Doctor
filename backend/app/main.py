from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.consult import router as consult_router
from app.api.vision import router as vision_router
from app.api.voice import router as voice_router
from app.api.stream import router as stream_router




app = FastAPI(title="AI Doctor Backend")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health():
    return {"status": "AI Doctor Backend is running"}

app.include_router(consult_router)
app.include_router(stream_router)
app.include_router(vision_router)
app.include_router(voice_router)





