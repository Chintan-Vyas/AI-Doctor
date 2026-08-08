# 🎤 Live Audio Streaming - Implementation Guide

## ✅ What's New

I've added **real-time audio streaming** functionality to your AI Doctor platform:

### Features Implemented:

1. **🎤 Live Voice Chat Page**
   - Real-time text input with AI responses
   - Instant voice synthesis of AI responses
   - Adjustable speech speed (100-200 WPM)
   - Chat history display
   - Toggle for voice responses on/off

2. **📡 Backend Streaming Endpoints**
   - `/stream/chat` - Streaming text responses with optional voice
   - `/stream/speak` - Text-to-speech streaming
   - `/stream/ws/chat` - WebSocket for real-time bidirectional communication
   - Voice response generation with background audio playback

3. **🎨 Enhanced UI**
   - New "🎤 Live Voice Chat" tab in sidebar
   - Real-time streaming response display
   - Audio player for AI voice responses
   - Speech speed control
   - Conversation history

## 🚀 How to Use

### Step 1: Start All Services

**Terminal 1 - Ollama (LLM):**
```powershell
ollama run llava:7b
```

**Terminal 2 - Backend Server:**
```powershell
cd C:\Users\vyasc\OneDrive\Desktop\AI-Doctor\backend
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

**Terminal 3 - Frontend (Streamlit):**
```powershell
cd C:\Users\vyasc\OneDrive\Desktop\AI-Doctor
streamlit run frontend/streamlit_app.py
```

### Step 2: Access Live Voice Chat

1. Open the app at `http://localhost:8501`
2. Click on **"🎤 Live Voice Chat"** in the sidebar
3. Adjust voice settings:
   - Toggle "Enable AI voice response" 
   - Set speech speed (100-200 WPM, default 150)
4. Type a medical question
5. Click **"📤 Send & Listen"**
6. AI responds with text AND voice!

## 🔧 Technical Details

### New Files Created:

**`backend/app/api/stream.py`**
- Real-time streaming endpoints
- WebSocket support for bidirectional chat
- Lazy-loaded Whisper STT and pyttsx3 TTS
- Async streaming response handling

### Updated Files:

**`backend/app/main.py`**
- Added CORS middleware for cross-origin requests
- Included stream router
- Support for WebSocket connections

**`frontend/streamlit_app.py`**
- New "🎤 Live Voice Chat" page
- Real-time streaming response handling
- Audio playback integration
- Chat history tracking

**`requirements.txt`**
- Added: `streamlit-webrtc`, `av`, `websockets`, `pyaudio`

## 📊 Architecture

```
Client (Streamlit)
    ↓
HTTP/WebSocket
    ↓
FastAPI Backend
    ├─ /stream/chat → Streaming Response
    ├─ /stream/speak → Text-to-Speech
    └─ /stream/ws/chat → WebSocket Real-time
    ↓
Ollama (llava:7b) + pyttsx3 (TTS)
```

## 🎯 Workflow

1. **User types message** in Streamlit app
2. **Sends to backend** via `/stream/chat` endpoint
3. **Backend processes:**
   - Stores in conversation memory
   - Sends to Ollama for response (streaming)
   - Streams text back to frontend in real-time
4. **Frontend displays:**
   - AI response text as it arrives
   - Streams text to user
5. **Voice generation (optional):**
   - If enabled, pyttsx3 synthesizes speech
   - Streams audio file back to frontend
   - Plays audio automatically

## 💡 Features

### ✅ Implemented:
- Real-time text streaming
- Text-to-speech voice synthesis
- Adjustable speech speed
- Chat history per session
- Conversation memory (context aware)
- Error handling with helpful messages
- Backend status indicator

### 🔄 Coming Soon (Future):
- Real-time voice input (speech-to-text streaming)
- Multi-user sessions
- Audio file upload support
- Voice activity detection
- Language selection

## 📝 Example Usage

```
User: "I have a persistent cough for 3 days"

AI Response (streaming):
"A persistent cough lasting 3 days can have several causes...
[streaming more text...]"

Voice: Plays back the response in a clear, natural voice
```

## 🐛 Troubleshooting

### "Request timed out"
- Ollama is processing - wait longer
- Try text-only (no image/audio) first
- Increase your computer's RAM allocation

### "Backend not available"
- Ensure uvicorn is running on port 8000
- Check: `http://127.0.0.1:8000/`
- Error should show in terminal

### Audio not playing
- Browser may need permission for audio
- Check browser console for errors
- Ensure speakers are working

### Slow response
- First request loads model - very slow
- Subsequent requests should be faster
- Reduce audio quality if needed

## 🔐 Privacy & Security

- All processing is **local** (no cloud)
- No data is stored permanently
- Session IDs are temporary
- Audio is generated locally with pyttsx3
- No API keys required

## 📞 Support

For issues:
1. Check terminal logs for error messages
2. Ensure all services are running
3. Try restarting all services
4. Check firewall settings (port 8000)

---

**Version**: 1.1.0  
**Last Updated**: 2026-02-07  
**Status**: ✅ Live Audio Streaming Ready
