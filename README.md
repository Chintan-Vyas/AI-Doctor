# 🏥 AI Doctor - Advanced Medical Consultation Platform

![Python](https://img.shields.io/badge/Python-3.11%2B-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110-green?logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-red?logo=streamlit&logoColor=white)
![Status](https://img.shields.io/badge/Status-Active%20Development-brightgreen)

A cutting-edge **multimodal AI medical consultation platform** powered by Ollama LLM (llava:7b), featuring real-time voice interaction, medical image analysis, and intelligent conversation memory.

## 🎯 Key Features

### **Multimodal Consultation**
- 📝 **Text Consultation** - Detailed symptom descriptions with natural language processing
- 🖼️ **Medical Image Analysis** - Analyze X-rays, CT scans, and medical images using Ollama's vision capabilities
- 🎤 **Voice Input** - Upload audio files for automatic speech-to-text conversion (Whisper)
- 🔊 **Voice Response** - AI doctor provides real-time spoken consultations (pyttsx3)
- 💬 **Live Streaming Chat** - Real-time text streaming with optional voice narration via WebSocket

### **Advanced Features**
- 🧠 **Conversation Memory** - Multi-turn dialogue tracking for context-aware responses
- ⚠️ **Risk Assessment** - Automated medical severity classification (HIGH/MODERATE/LOW)
- 📊 **Consultation History** - Track all medical consultations with timestamps
- 🔐 **Privacy-First** - **100% local processing** - No cloud storage, no external API calls
- ⚡ **Real-time Streaming** - Server-sent events (SSE) and WebSocket for low-latency responses

---

## 🛠️ Technology Stack

### **Backend**
- **Framework**: FastAPI (modern, high-performance Python web framework)
- **Server**: Uvicorn (ASGI server)
- **LLM Integration**: Ollama (local LLM inference engine)
- **Speech-to-Text**: OpenAI Whisper (transformer-based STT)
- **Text-to-Speech**: pyttsx3 (offline TTS engine)

### **Frontend**
- **UI Framework**: Streamlit (rapid web app development in Python)
- **Real-time Communication**: WebSocket + Server-Sent Events (SSE)
- **Audio Processing**: Streamlit-webrtc for audio capture

### **AI/ML Components**
- Vision: Ollama's `llava:7b` (multimodal LLM)
- STT: OpenAI Whisper Base Model
- Image Processing: OpenCV, Pillow
- Deep Learning: PyTorch, torchvision, torchaudio

---

## 📋 Prerequisites

### **System Requirements**
- **OS**: Windows 10+, macOS 11+, or Linux (Ubuntu 20.04+)
- **Processor**: Intel i5/i7 or equivalent (with AVX support)
- **RAM**: 16GB minimum (32GB recommended for optimal performance)
- **Storage**: 50GB free disk space (for models and data)
- **GPU** (Optional): NVIDIA GPU with CUDA support for faster inference

### **Software Requirements**
- **Python**: 3.11 or higher
- **Ollama**: Latest version (Download from https://ollama.ai)
- **FFmpeg**: For audio processing (Windows: included in some distributions, Linux: `apt-get install ffmpeg`)
- **Git**: For version control

### **Required Ollama Models**
- `ollama pull llava:7b` - Multimodal vision-language model (~4.7GB)

---

## ⚡ Quick Start Guide

### **Step 1: Clone & Setup Virtual Environment**

```powershell
# Navigate to project directory
cd C:\Users\YourUsername\Desktop\AI-Doctor

# Create Python virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### **Step 2: Install Dependencies**

```powershell
# Install all required packages
pip install -r requirements.txt

# Verify Ollama is installed and running
ollama --version
```

### **Step 3: Setup Ollama Model**

```powershell
# Pull the llava:7b model (one-time download, ~4.7GB)
ollama pull llava:7b

# Verify model was downloaded
ollama list
```

### **Step 4: Run the Application (3 Terminals)**

**Terminal 1 - Start Ollama Server:**
```powershell
ollama serve
# Output: Listening on 127.0.0.1:11434
```

**Terminal 2 - Start Backend Server:**
```powershell
cd backend
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
# Output: Uvicorn running on http://127.0.0.1:8000
```

**Terminal 3 - Start Frontend:**
```powershell
streamlit run frontend/streamlit_app.py
# Output: You can now view your Streamlit app in your browser at http://localhost:8501
```

**Important: always run services using the project's virtual environment**

If you encounter binary or import errors (for example `numpy.dtype size changed`), it's usually caused by running commands with the system Python instead of the project's `venv`. Use these exact commands from the project root to ensure the correct interpreter is used:

```powershell
# Activate venv (PowerShell)
.\venv\Scripts\Activate.ps1

# Start Ollama (separate terminal)
# ollama serve

# Start backend using venv python
& ".\venv\Scripts\python.exe" -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload

# Start frontend using venv streamlit
& ".\venv\Scripts\streamlit.exe" run frontend/streamlit_app.py
```

If you prefer not to activate the venv, prefix commands with the venv executables as shown above to avoid mixing system and virtual packages.

Troubleshooting tip:
- If you see `ValueError: numpy.dtype size changed`, reinstall `numpy` and `pandas` inside the venv:

```powershell
& ".\venv\Scripts\python.exe" -m pip install --upgrade --force-reinstall numpy pandas
```

✨ **Application automatically opens** at `http://localhost:8501`

---

## 📖 User Guide

### **Page 1: 🏥 New Consultation**

#### **Input Methods:**
1. **📝 Text Tab** - Describe symptoms in detail (most accurate)
   - Example: "I have been experiencing chest pain for 2 days, especially when breathing deeply"

2. **🖼️ Image Tab** - Upload medical images for analysis
   - Supported: X-ray, CT scan, MRI, ultrasound images (JPEG, PNG)
   - System will analyze visible findings

3. **🎤 Voice Tab** - Upload audio files (MP3, WAV, OGG)
   - Audio automatically converted to text using Whisper
   - Allows hands-free symptom description

4. **💬 Quick Chat** - Pre-written medical questions for guidance

#### **Response Components:**
- **📊 Risk Assessment**: HIGH (🔴) / MODERATE (🟡) / LOW (🟢)
- **📝 Analysis**: Detailed AI medical analysis
- **🔊 Voice Response**: AI doctor speaks the analysis using text-to-speech
- **⚠️ Safety Notice**: Medical disclaimers and recommendations

### **Page 2: 🎤 Live Voice Chat**

#### **Real-time Streaming Consultation:**
- Type or speak a medical question
- AI responds with **streaming text** (no waiting for full response)
- Optional **voice narration** with adjustable speech rate (50-300 WPM)
- View complete conversation history
- Maintain context across multiple turns

### **Pages 3-5: Additional Features**
- **📊 Consultation History** - All past consultations with timestamps and risk levels
- **💬 Chat History** - Complete conversation logs with session information
- **ℹ️ About** - Privacy policy, technical details, disclaimers

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────┐
│     Streamlit Frontend (localhost:8501) │
│                                         │
│  • New Consultation                     │
│  • Live Voice Chat (WebSocket)          │
│  • Consultation History                 │
│  • Chat History                         │
└────────────────┬────────────────────────┘
                 │ HTTP/WebSocket
                 ▼
┌─────────────────────────────────────────┐
│    FastAPI Backend (localhost:8000)     │
│                                         │
│  ┌───────────────────────────────────┐  │
│  │ API Routers:                      │  │
│  │ • /consult - Main consultation    │  │
│  │ • /stream - Real-time streaming   │  │
│  │ • /voice - Audio processing       │  │
│  │ • /vision - Image analysis        │  │
│  └───────────────────────────────────┘  │
│                                         │
│  ┌───────────────────────────────────┐  │
│  │ Core Services:                    │  │
│  │ • memory.py - Conversation store  │  │
│  │ • medical_guard.py - Risk assess  │  │
│  │ • tts_engine.py - Voice gen       │  │
│  └───────────────────────────────────┘  │
└────────────────┬────────────────────────┘
                 │ HTTP REST
                 ▼
┌─────────────────────────────────────────┐
│   Ollama LLM Server (localhost:11434)   │
│                                         │
│  Model: llava:7b (Multimodal)           │
│  • Text generation                      │
│  • Vision capabilities                  │
│  • Medical reasoning                    │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│      Local Processing Pipeline          │
│                                         │
│  STT: Whisper Base Model                │
│  TTS: pyttsx3                           │
│  Vision: OpenCV + Pillow                │
│  (All offline - No cloud calls)         │
└─────────────────────────────────────────┘
```

---

## 📡 API Endpoints Reference

### **Consultation Endpoints**

#### **POST /consult/** - Unified Medical Consultation
Submit text, image, and/or audio for medical analysis.

```bash
# Example: Text consultation
POST http://localhost:8000/consult/
Content-Type: multipart/form-data

session_id: abc123
text: "I have a persistent cough and fever for 3 days"
speak: true

# Response:
{
  "analysis": "Based on your symptoms...",
  "risk_level": "MODERATE",
  "safety_notice": "Please seek medical attention...",
  "audio_reply": "data/tts/uuid.wav"
}
```

#### **POST /stream/chat** - Real-time Streaming Chat
Stream text response with optional voice.

```bash
POST http://localhost:8000/stream/chat
Query Parameters:
  - session_id: string (required)
  - message: string (required)
  - use_voice: boolean (default: true)
  - speech_rate: int (50-300 WPM, default: 150)

# Response: Server-Sent Events (text/event-stream)
data: {"type": "text", "content": "Based on..."}
data: {"type": "text", "content": " your symptoms..."}
data: {"type": "audio", "data": "hex_encoded_wav"}
data: {"type": "done"}
```

#### **WebSocket /stream/ws/chat** - Real-time Bidirectional Chat
Full-duplex WebSocket for true real-time consultation.

```javascript
// Client side
const ws = new WebSocket("ws://localhost:8000/stream/ws/chat");

ws.send(JSON.stringify({
  session_id: "abc123",
  message: "What should I do about fever?",
  use_voice: true,
  speech_rate: 150
}));

ws.onmessage = (event) => {
  const data = JSON.parse(event.data);
  if (data.type === "text") console.log(data.content);
  if (data.type === "audio") playAudio(data.data);
};
```

#### **POST /stream/speak** - Text-to-Speech
Convert any text to speech audio file.

```bash
POST http://localhost:8000/stream/speak
Query Parameters:
  - text: string (required)
  - speed: int (75-300 WPM, default: 150)

# Response: audio/wav stream
```

#### **POST /vision** - Medical Image Analysis
Analyze medical images without text input.

```bash
POST http://localhost:8000/vision
Content-Type: multipart/form-data

image: <file>
question: "What do you observe in this X-ray?"
```

#### **POST /voice** - Audio Upload & Processing
Upload audio file for STT and medical consultation.

```bash
POST http://localhost:8000/voice
Content-Type: multipart/form-data

audio: <file.wav>
session_id: abc123
```

---

## 🔧 Configuration

### **Environment Variables**

Create a `.env` file in the project root:

```env
# Backend Configuration
BACKEND_HOST=127.0.0.1
BACKEND_PORT=8000

# Ollama Configuration
OLLAMA_BASE_URL=http://127.0.0.1:11434
OLLAMA_MODEL=llava:7b

# TTS Configuration
TTS_RATE=150              # Speaking rate (WPM)
TTS_VOLUME=0.95           # Volume (0.0-1.0)

# STT Configuration (Whisper)
WHISPER_MODEL=base        # Options: tiny, base, small, medium, large
```

---

## 🐛 Troubleshooting

### **Common Issues**

| Issue | Cause | Solution |
|-------|-------|----------|
| `ModuleNotFoundError` | Dependencies not installed | `pip install -r requirements.txt` |
| `Ollama connection refused` | Ollama server not running | Run `ollama serve` in Terminal 1 |
| `llava:7b not found` | Model not downloaded | Run `ollama pull llava:7b` |
| `WebSocket connection failed` | Frontend/Backend mismatch | Check both servers are running |
| `Audio not working` | pyttsx3 configuration issue | On Windows: Install SAPI5 voices |
| `Slow inference` | Low RAM/GPU | Close other applications |

---

## 📊 Project Structure

```
AI-Doctor/
├── backend/
│   ├── app/
│   │   ├── main.py                 # FastAPI application entry
│   │   ├── api/
│   │   │   ├── consult.py           # Consultation endpoint
│   │   │   ├── stream.py            # Streaming/WebSocket endpoints
│   │   │   ├── vision.py            # Image analysis endpoint
│   │   │   └── voice.py             # Voice processing endpoint
│   │   ├── core/
│   │   │   ├── __init__.py          # Shared configuration
│   │   │   ├── memory.py            # Conversation memory
│   │   │   ├── medical_guard.py     # Risk assessment
│   │   │   └── tts_engine.py        # Text-to-speech engine
│   │   └── schemas/                 # Pydantic models
│   ├── data/
│   │   ├── uploads/                 # Uploaded medical images
│   │   ├── audio/                   # Temporary audio files
│   │   └── tts/                     # Generated speech files
│   └── requirements.txt             # Backend dependencies
├── frontend/
│   └── streamlit_app.py             # Streamlit UI application
├── requirements.txt                 # Main dependencies
├── README.md                        # This file
└── .env                             # Environment variables
```

---

## 🔐 Privacy & Security

### **Data Handling**
- ✅ **100% Local Processing** - No data sent to external services
- ✅ **Temporary Storage** - Files deleted immediately after processing
- ✅ **Session-based Memory** - Conversation history in RAM only
- ✅ **No Persistence** - By default, no permanent records

### **Medical Disclaimers**
⚠️ **CRITICAL:**
- For **informational purposes only** - NOT a diagnostics tool
- Never replace professional medical consultation
- Always consult qualified healthcare providers
- Not suitable for emergencies (use 911/emergency services)

---

## 🤝 Contributing

Contributions welcome! Please fork and submit pull requests.

---

## 📝 License

MIT License - See LICENSE file for details.

---

**Version**: 1.0.0 | **Status**: ✅ Production Ready | **Last Updated**: February 15, 2026
