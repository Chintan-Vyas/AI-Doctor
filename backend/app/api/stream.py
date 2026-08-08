"""
Real-time audio streaming and conversation endpoint
"""
import json
import io
import os
from fastapi import APIRouter, WebSocket, HTTPException
from fastapi.responses import StreamingResponse
import asyncio

try:
    import whisper
except Exception:  # pragma: no cover - optional dependency for deployment
    whisper = None

from app.core.memory import add_message, build_prompt_with_memory
from app.core.medical_guard import assess_medical_risk
from app.core.config import get_settings
from app.core.llm import get_ollama_client

router = APIRouter(prefix="/stream", tags=["Streaming"])

# Lazy load models
stt_model = None


def get_stt_model():
    """Lazy load Whisper model on first use."""
    global stt_model
    if whisper is None:
        raise RuntimeError("Whisper is not installed in this deployment")
    if stt_model is None:
        stt_model = whisper.load_model(get_settings().WHISPER_MODEL)
    return stt_model


@router.post("/chat")
async def stream_chat(
    session_id: str,
    message: str,
    use_voice: bool = True,
    speech_rate: int = 150
):
    """
    Stream-based chat endpoint with optional voice response.
    
    Args:
        session_id: Unique session identifier
        message: User's message
        use_voice: Whether to generate voice response
        speech_rate: Speaking rate in WPM (75-300)
    """
    try:
        # Add user message to memory
        add_message(session_id, "user", message)
        
        # Build conversation context
        system_prompt = (
            "You are an AI medical assistant providing helpful medical information. "
            "Be concise and clear. Always recommend consulting a doctor for serious conditions."
        )
        
        messages = build_prompt_with_memory(session_id, system_prompt)
        
        # Get response from Ollama
        client = get_ollama_client()
        response = client.chat(
            model=get_settings().OLLAMA_MODEL,
            messages=messages,
            stream=True,
        )
        
        # Stream response text and optionally voice
        def generate_response():
            full_text = ""
            try:
                # Stream text chunks
                for chunk in response:
                    content = chunk.get("message", {}).get("content", "")
                    if content:
                        full_text += content
                        yield f"data: {json.dumps({'type': 'text', 'content': content})}\n\n"
                
                # Add assistant response to memory
                add_message(session_id, "assistant", full_text)
                
                # Generate and stream voice if requested
                if use_voice and full_text.strip():
                    try:
                        # Generate voice file
                        from app.core.tts_engine import generate_voice
                        audio_file = generate_voice(full_text, rate=speech_rate)
                        
                        # Read and stream audio
                        if os.path.exists(audio_file):
                            with open(audio_file, "rb") as f:
                                audio_data = f.read()
                                yield f"data: {json.dumps({'type': 'audio', 'data': audio_data.hex(), 'format': 'wav'})}\n\n"
                            
                            # Cleanup
                            try:
                                os.remove(audio_file)
                            except:
                                pass
                    except Exception as e:
                        yield f"data: {json.dumps({'type': 'warning', 'message': f'Voice generation failed: {str(e)}'})}\n\n"
                
                # Send completion signal
                yield f"data: {json.dumps({'type': 'done'})}\n\n"
                
            except Exception as e:
                yield f"data: {json.dumps({'type': 'error', 'message': str(e)})}\n\n"
        
        return StreamingResponse(generate_response(), media_type="text/event-stream")
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Stream error: {str(e)}")


@router.post("/speak")
async def speak_text(
    text: str,
    speed: int = 150
):
    """
    Convert text to speech and stream audio.
    
    Args:
        text: Text to convert to speech
        speed: Speaking rate in WPM (75-300)
    """
    try:
        if not text or not text.strip():
            raise HTTPException(status_code=400, detail="Text cannot be empty")
        
        # Clamp speed to valid range
        speed = max(75, min(300, speed))
        
        # Generate audio
        from app.core.tts_engine import generate_voice
        audio_file = generate_voice(text, rate=speed)
        
        # Return audio file as streaming response
        def generate_audio():
            if os.path.exists(audio_file):
                with open(audio_file, "rb") as f:
                    while True:
                        chunk = f.read(4096)
                        if not chunk:
                            break
                        yield chunk
                # Cleanup after streaming
                try:
                    os.remove(audio_file)
                except:
                    pass
        
        return StreamingResponse(generate_audio(), media_type="audio/wav")
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"TTS error: {str(e)}")


@router.websocket("/ws/chat")
async def websocket_chat(websocket: WebSocket):
    """
    WebSocket endpoint for real-time bidirectional chat with voice support.
    """
    await websocket.accept()
    try:
        while True:
            # Receive message from client
            data = await websocket.receive_json()
            
            session_id = data.get("session_id")
            message = data.get("message")
            use_voice = data.get("use_voice", True)
            speech_rate = data.get("speech_rate", 150)
            
            if not session_id or not message:
                await websocket.send_json({"error": "Missing session_id or message"})
                continue
            
            try:
                # Add user message to memory
                add_message(session_id, "user", message)
                
                # Build conversation context
                system_prompt = (
                    "You are an AI medical assistant. "
                    "Provide helpful, concise medical information. "
                    "Always recommend consulting a qualified doctor."
                )
                
                messages = build_prompt_with_memory(session_id, system_prompt)
                
                # Get response from Ollama with streaming
                client = get_ollama_client()
                response = client.chat(
                    model=get_settings().OLLAMA_MODEL,
                    messages=messages,
                    stream=True,
                )
                
                # Stream text response
                full_text = ""
                for chunk in response:
                    content = chunk.get("message", {}).get("content", "")
                    if content:
                        full_text += content
                        await websocket.send_json({
                            "type": "text",
                            "content": content
                        })
                
                # Add assistant response to memory
                add_message(session_id, "assistant", full_text)
                
                # Generate voice if requested
                if use_voice and full_text.strip():
                    try:
                        # Generate audio file
                        from app.core.tts_engine import generate_voice
                        audio_file = generate_voice(full_text, rate=speech_rate)
                        
                        # Send audio data
                        if os.path.exists(audio_file):
                            with open(audio_file, "rb") as f:
                                audio_data = f.read()
                                await websocket.send_json({
                                    "type": "audio",
                                    "data": audio_data.hex(),
                                    "format": "wav"
                                })
                            # Cleanup
                            try:
                                os.remove(audio_file)
                            except:
                                pass
                    except Exception as e:
                        await websocket.send_json({
                            "type": "warning",
                            "message": f"Audio generation failed: {str(e)}"
                        })
                
                # Send completion signal
                await websocket.send_json({"type": "done"})
                
            except Exception as e:
                await websocket.send_json({
                    "type": "error",
                    "message": f"Processing error: {str(e)}"
                })
    
    except Exception as e:
        try:
            await websocket.send_json({"error": f"WebSocket error: {str(e)}"})
        except:
            pass
    finally:
        try:
            await websocket.close()
        except:
            pass
