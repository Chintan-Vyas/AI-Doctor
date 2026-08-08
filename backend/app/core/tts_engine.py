import os
import uuid
import pyttsx3
import io
from typing import Optional, Generator

AUDIO_OUTPUT_DIR = "backend/data/tts"
os.makedirs(AUDIO_OUTPUT_DIR, exist_ok=True)

# Initialize TTS Engine with optimized settings
engine = pyttsx3.init()
engine.setProperty("rate", 150)      # Speaking speed (words per minute)
engine.setProperty("volume", 0.95)   # Volume level (0.0 to 1.0)

# Try to use SAPI5 on Windows for better quality
try:
    voices = engine.getProperty("voices")
    if voices:
        engine.setProperty("voice", voices[0].id)  # Use first available voice
except Exception as e:
    print(f"Warning: Could not set voice properties: {e}")


def generate_voice(text: str, rate: int = 150, volume: float = 0.95) -> str:
    """
    Generate speech from text and save to file.
    
    Args:
        text: Text to convert to speech
        rate: Speaking rate (75-300 WPM)
        volume: Volume level (0.0-1.0)
    
    Returns:
        Path to generated audio file
    """
    try:
        if not text or not text.strip():
            raise ValueError("Text input cannot be empty")
        
        file_name = f"{uuid.uuid4()}.wav"
        output_path = os.path.join(AUDIO_OUTPUT_DIR, file_name)
        
        # Set TTS parameters
        engine.setProperty("rate", max(75, min(300, rate)))  # Clamp rate to valid range
        engine.setProperty("volume", max(0.0, min(1.0, volume)))  # Clamp volume to 0-1
        
        # Generate and save audio
        engine.save_to_file(text, output_path)
        engine.runAndWait()
        
        # Verify file was created
        if os.path.exists(output_path) and os.path.getsize(output_path) > 0:
            return output_path
        else:
            raise RuntimeError(f"Audio file generation failed or file is empty")
    
    except Exception as e:
        raise RuntimeError(f"TTS generation error: {str(e)}")


def generate_voice_chunked(text: str, chunk_size: int = 100) -> Generator[bytes, None, None]:
    """
    Generate speech in chunks for streaming.
    
    Args:
        text: Text to convert to speech
        chunk_size: Approximate characters per chunk
    
    Yields:
        Audio data chunks
    """
    try:
        # Split text into chunks
        chunks = []
        words = text.split()
        current_chunk = []
        current_length = 0
        
        for word in words:
            if current_length + len(word) > chunk_size:
                if current_chunk:
                    chunks.append(" ".join(current_chunk))
                current_chunk = [word]
                current_length = len(word)
            else:
                current_chunk.append(word)
                current_length += len(word) + 1  # +1 for space
        
        if current_chunk:
            chunks.append(" ".join(current_chunk))
        
        # Generate audio for each chunk
        for i, chunk in enumerate(chunks):
            try:
                temp_file = os.path.join(AUDIO_OUTPUT_DIR, f"{uuid.uuid4()}.wav")
                engine.save_to_file(chunk, temp_file)
                engine.runAndWait()
                
                # Read and yield audio data
                if os.path.exists(temp_file):
                    with open(temp_file, "rb") as f:
                        audio_data = f.read()
                        yield audio_data
                    # Cleanup
                    try:
                        os.remove(temp_file)
                    except:
                        pass
            except Exception as e:
                print(f"Error generating chunk {i}: {e}")
                continue
    
    except Exception as e:
        raise RuntimeError(f"Chunked TTS generation error: {str(e)}")


def get_voice_info() -> dict:
    """Get current TTS engine configuration."""
    try:
        return {
            "engine": "pyttsx3",
            "rate": engine.getProperty("rate"),
            "volume": engine.getProperty("volume"),
            "voices_available": len(engine.getProperty("voices")) or 0
        }
    except Exception as e:
        return {"error": str(e)}
