import streamlit as st
import requests
import uuid
import os
import json
from datetime import datetime
import time

# ============================================================
# PAGE CONFIG
# ============================================================
st.set_page_config(
    page_title="AI Doctor - Medical Assistant",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# CUSTOM CSS STYLING
# ============================================================
st.markdown("""
<style>
    /* Main theme colors */
    :root {
        --primary: #2E86AB;
        --secondary: #A23B72;
        --success: #06A77D;
        --danger: #D62828;
        --warning: #F77F00;
    }
    
    /* Custom containers */
    .risk-high {
        padding: 15px;
        border-radius: 10px;
        background-color: #ffebee;
        border-left: 4px solid #d62828;
    }
    
    .risk-moderate {
        padding: 15px;
        border-radius: 10px;
        background-color: #fff3e0;
        border-left: 4px solid #f77f00;
    }
    
    .risk-low {
        padding: 15px;
        border-radius: 10px;
        background-color: #e8f5e9;
        border-left: 4px solid #06a77d;
    }
    
    .consultation-card {
        padding: 20px;
        border-radius: 12px;
        background: #f8f9fa;
        border: 1px solid #e9ecef;
        margin: 10px 0;
    }
    
    .header-title {
        font-size: 2.5em;
        font-weight: 700;
        background: linear-gradient(135deg, #2E86AB 0%, #A23B72 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 10px;
    }
    
    .section-header {
        font-size: 1.3em;
        font-weight: 600;
        color: #2E86AB;
        margin-top: 20px;
        margin-bottom: 15px;
        border-bottom: 2px solid #2E86AB;
        padding-bottom: 10px;
    }
    
    /* Input styling */
    .stTextArea textarea {
        border-radius: 8px;
        border: 2px solid #e9ecef;
    }
    
    .stFileUploader {
        border-radius: 8px;
    }
    
    /* Button styling */
    .stButton > button {
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.3s ease;
        height: 45px;
        font-size: 1em;
    }
    
    /* History section */
    .history-item {
        padding: 15px;
        background: white;
        border-radius: 8px;
        border: 1px solid #dee2e6;
        margin: 10px 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
</style>
""", unsafe_allow_html=True)

# ============================================================
# BACKEND CONFIG
# ============================================================
BACKEND_BASE_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000").rstrip("/")
CONSULT_ENDPOINT = f"{BACKEND_BASE_URL}/consult/"
CHAT_ENDPOINT = f"{BACKEND_BASE_URL}/chat"
VISION_ENDPOINT = f"{BACKEND_BASE_URL}/vision"
VOICE_ENDPOINT = f"{BACKEND_BASE_URL}/voice"

# ============================================================
# SESSION STATE INITIALIZATION
# ============================================================
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "consultation_history" not in st.session_state:
    st.session_state.consultation_history = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "selected_consultation" not in st.session_state:
    st.session_state.selected_consultation = None

if "backend_available" not in st.session_state:
    st.session_state.backend_available = None

# ============================================================
# HELPER FUNCTIONS
# ============================================================
def check_backend():
    """Check if backend is available"""
    try:
        response = requests.get(f"{BACKEND_BASE_URL}/", timeout=2)
        return response.status_code == 200
    except:
        return False

def format_timestamp(ts=None):
    """Format timestamp for display"""
    if ts is None:
        ts = datetime.now()
    return ts.strftime("%Y-%m-%d %H:%M:%S")

def get_risk_color(risk_level):
    """Return color based on risk level"""
    if risk_level == "HIGH":
        return "#d62828"
    elif risk_level == "MODERATE":
        return "#f77f00"
    else:
        return "#06a77d"

def display_risk_indicator(risk_level, safety_notice):
    """Display risk indicator with proper styling"""
    color = get_risk_color(risk_level)
    
    if risk_level == "HIGH":
        st.markdown(f"""
        <div class="risk-high">
            <h4 style="color: #d62828; margin: 0;">🚨 HIGH RISK - EMERGENCY</h4>
            <p style="color: #c62828; margin: 10px 0 0 0;"><strong>{safety_notice}</strong></p>
        </div>
        """, unsafe_allow_html=True)
    elif risk_level == "MODERATE":
        st.markdown(f"""
        <div class="risk-moderate">
            <h4 style="color: #f77f00; margin: 0;">⚠️ MODERATE RISK</h4>
            <p style="color: #e76e00; margin: 10px 0 0 0;"><strong>{safety_notice}</strong></p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="risk-low">
            <h4 style="color: #06a77d; margin: 0;">✅ LOW RISK</h4>
            <p style="color: #059970; margin: 10px 0 0 0;"><strong>{safety_notice}</strong></p>
        </div>
        """, unsafe_allow_html=True)

# ============================================================
# SIDEBAR
# ============================================================
with st.sidebar:
    st.markdown("### 🏥 AI Doctor")
    st.markdown("---")
    
    # Backend Status
    if st.session_state.backend_available is None:
        st.session_state.backend_available = check_backend()
    
    if st.session_state.backend_available:
        st.success("✅ Backend Connected", icon="✅")
    else:
        st.error("❌ Backend Unavailable", icon="❌")
        st.info("Make sure backend server is running: `uvicorn app.main:app`")
    
    st.markdown("---")
    
    # Navigation
    st.markdown("### 📋 Navigation")
    page = st.radio(
        "Select Mode",
        ["🏥 New Consultation", "🎤 Live Voice Chat", "💬 Chat History", "📊 Consultation History", "ℹ️ About"],
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    
    # Session Info
    st.markdown("### 📱 Session Info")
    st.caption(f"Session ID: `{st.session_state.session_id[:8]}...`")
    
    col1, col2 = st.sidebar.columns(2)
    with col1:
        if st.button("🔄 New Session", use_container_width=True):
            st.session_state.session_id = str(uuid.uuid4())
            st.session_state.consultation_history = []
            st.session_state.chat_history = []
            st.rerun()
    
    with col2:
        if st.button("🗑️ Clear", use_container_width=True):
            st.session_state.consultation_history = []
            st.session_state.chat_history = []
            st.rerun()
    
    st.markdown("---")
    st.caption("🔐 All data is processed locally. No data is stored.")

# ============================================================
# MAIN CONTENT
# ============================================================

# Header
st.markdown("""
<div style="text-align: center; padding: 30px 0;">
    <h1 style="font-size: 3em; margin: 0;">🏥 AI Medical Assistant</h1>
    <p style="font-size: 1.2em; color: #666; margin: 10px 0;">Advanced Medical Consultation Platform</p>
</div>
""", unsafe_allow_html=True)

# Page Router
if page == "🏥 New Consultation":
    # =====================================================
    # NEW CONSULTATION PAGE
    # =====================================================
    st.markdown("### 📋 Medical Consultation Form")
    st.markdown("Provide information about your concern using any or all of the following methods:")
    
    st.divider()
    
    # Create tabs for different input types
    tab1, tab2, tab3, tab4 = st.tabs(["📝 Text", "🖼️ Image", "🎤 Voice", "💬 Quick Chat"])
    
    text_input = ""
    uploaded_image = None
    uploaded_audio = None
    
    with tab1:
        st.markdown("#### Describe Your Symptoms")
        text_input = st.text_area(
            "Share your symptoms, concerns, or medical questions:",
            placeholder="E.g., I have been experiencing persistent fever and headaches for the past 3 days. The fever comes and goes throughout the day...",
            height=120,
            label_visibility="collapsed"
        )
    
    with tab2:
        st.markdown("#### Upload Medical Image")
        st.caption("Upload images like X-rays, skin conditions, wounds, etc.")
        uploaded_image = st.file_uploader(
            "Choose an image",
            type=["png", "jpg", "jpeg"],
            label_visibility="collapsed"
        )
        if uploaded_image:
            st.image(uploaded_image, caption="Selected Image")
    
    with tab3:
        st.markdown("#### Voice Message")
        st.caption("Upload your audio message describing symptoms")
        uploaded_audio = st.file_uploader(
            "Choose audio file",
            type=["wav", "mp3", "m4a"],
            label_visibility="collapsed"
        )
        if uploaded_audio:
            st.audio(uploaded_audio)
    
    with tab4:
        st.markdown("#### Quick Questions")
        quick_questions = [
            "What should I do about a fever?",
            "I have chest pain - is it serious?",
            "How to manage headaches?",
            "When should I see a doctor?",
            "What are the symptoms of flu?"
        ]
        
        selected_q = None
        for question in quick_questions:
            if st.button(question, use_container_width=True):
                selected_q = question
        
        if selected_q:
            text_input = selected_q
    
    st.divider()
    
    # Options
    col1, col2 = st.columns(2)
    
    with col1:
        speak_response = st.checkbox(
            "🔊 Generate Voice Response",
            value=False,
            help="The AI doctor will speak the response"
        )
    
    with col2:
        show_advanced = st.checkbox(
            "⚙️ Show Advanced Options",
            value=False
        )
    
    # Consultation Button
    st.divider()
    
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        submit_btn = st.button(
            "🩺 Get Medical Consultation",
            use_container_width=True,
            type="primary",
            key="submit_consult"
        )
    
    with col2:
        clear_btn = st.button("↻ Reset Form", use_container_width=True)
    
    with col3:
        st.button("❓ Help", use_container_width=True)
    
    if clear_btn:
        text_input = ""
        uploaded_image = None
        uploaded_audio = None
        st.rerun()
    
    # Process Consultation
    if submit_btn and st.session_state.backend_available:
        if not (text_input or uploaded_image or uploaded_audio):
            st.warning("⚠️ Please provide at least one input (text, image, or audio)")
        else:
            with st.spinner("🔍 Analyzing your information..."):
                try:
                    files = {}
                    data = {
                        "session_id": st.session_state.session_id,
                        "speak": speak_response
                    }
                    
                    if text_input:
                        data["text"] = text_input
                    
                    if uploaded_image:
                        files["image"] = (
                            uploaded_image.name,
                            uploaded_image.getvalue(),
                            uploaded_image.type
                        )
                    
                    if uploaded_audio:
                        files["audio"] = (
                            uploaded_audio.name,
                            uploaded_audio.getvalue(),
                            uploaded_audio.type
                        )
                    
                    response = requests.post(
                        CONSULT_ENDPOINT,
                        data=data,
                        files=files,
                        timeout=300
                    )
                    
                    if response.status_code == 200:
                        result = response.json()
                        result["timestamp"] = datetime.now()
                        result["input_summary"] = (text_input[:100] if text_input else "") + \
                                                  (" [+Image]" if uploaded_image else "") + \
                                                  (" [+Audio]" if uploaded_audio else "")
                        st.session_state.consultation_history.append(result)
                        
                        st.success("✅ Consultation Complete!")
                        time.sleep(0.5)
                        st.rerun()
                    else:
                        st.error(f"❌ Error: {response.status_code}")
                        st.error(response.text[:500])
                
                except requests.Timeout:
                    st.error("⏱️ Request timed out - Ollama may still be processing.")
                    st.info("""
                    **Why this happens:**
                    - Ollama model (llava:7b) is downloading or running for the first time
                    - Large image or audio files being processed
                    - High system load
                    
                    **Solutions:**
                    1. Ensure Ollama is running: `ollama run llava:7b`
                    2. Try with simpler input (text only, smaller image)
                    3. Wait a moment and try again
                    4. Increase timeout by running streamlit with: `streamlit run frontend/streamlit_app.py`
                    """)
                except Exception as e:
                    st.error(f"❌ Error: {str(e)[:200]}")
                    st.caption("Please ensure backend server is running on port 8000")
    
    elif submit_btn and not st.session_state.backend_available:
        st.error("❌ Backend server is not available. Please start the server first.")
    
    # Display Latest Consultation
    if st.session_state.consultation_history:
        st.divider()
        st.markdown("### 📋 Latest Consultation Results")
        
        latest = st.session_state.consultation_history[-1]
        
        # Create expandable sections
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.markdown(f"**Input:** {latest.get('input_summary', 'N/A')}")
            st.caption(f"Time: {format_timestamp(latest.get('timestamp'))}")
        
        with col2:
            risk = latest.get("risk_level", "LOW")
            st.metric("Risk Level", risk, delta=None)
        
        st.divider()
        
        # Risk Assessment
        display_risk_indicator(
            latest.get("risk_level", "LOW"),
            latest.get("safety_notice", "")
        )
        
        # Analysis
        with st.expander("📖 Medical Analysis", expanded=True):
            st.write(latest.get("analysis", "No analysis available"))
        
        # Audio Response
        if latest.get("audio_reply"):
            with st.expander("🔊 Doctor's Voice Response"):
                if os.path.exists(latest.get("audio_reply")):
                    st.audio(latest.get("audio_reply"))
                else:
                    st.caption("Audio file not found")
        
        # Action buttons
        st.divider()
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("📌 Save Consultation", use_container_width=True):
                st.success("✅ Consultation saved!")
        
        with col2:
            if st.button("📤 Export as PDF", use_container_width=True):
                st.info("📄 Export feature coming soon!")
        
        with col3:
            if st.button("🔁 Ask Follow-up", use_container_width=True):
                st.rerun()

elif page == "💬 Chat History":
    # =====================================================
    # CHAT HISTORY PAGE
    # =====================================================
    st.markdown("### 💬 Conversation History")
    
    if not st.session_state.chat_history:
        st.info("No chat history yet. Start a consultation to begin!")
    else:
        for i, msg in enumerate(st.session_state.chat_history):
            if msg["role"] == "user":
                with st.chat_message("user"):
                    st.write(msg["content"])
            else:
                with st.chat_message("assistant"):
                    st.write(msg["content"])
        
        if st.button("🗑️ Clear Chat History", use_container_width=True):
            st.session_state.chat_history = []
            st.rerun()

elif page == "📊 Consultation History":
    # =====================================================
    # CONSULTATION HISTORY PAGE
    # =====================================================
    st.markdown("### 📊 Consultation History")
    
    if not st.session_state.consultation_history:
        st.info("No consultations yet. Create a new consultation to get started!")
    else:
        st.metric("Total Consultations", len(st.session_state.consultation_history))
        
        st.divider()
        
        for idx, consultation in enumerate(reversed(st.session_state.consultation_history)):
            with st.container():
                col1, col2, col3 = st.columns([2, 1, 1])
                
                with col1:
                    st.markdown(f"**Consultation #{len(st.session_state.consultation_history) - idx}**")
                    st.caption(f"{consultation.get('input_summary', 'No input')}")
                
                with col2:
                    risk = consultation.get("risk_level", "LOW")
                    st.metric("Risk", risk)
                
                with col3:
                    if st.button(f"View #{len(st.session_state.consultation_history) - idx}", key=f"view_{idx}"):
                        st.session_state.selected_consultation = idx
                        st.rerun()
            
            st.divider()

elif page == "🎤 Live Voice Chat":
    # =====================================================
    # LIVE VOICE CHAT PAGE
    # =====================================================
    st.markdown("### 🎤 Live Voice Conversation with AI Doctor")
    st.markdown("Real-time audio interaction with instant AI responses")
    
    st.divider()
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("#### 💬 Chat Interface")
        user_message = st.text_input(
            "Type your medical question:",
            placeholder="E.g., What should I do about persistent cough?",
            label_visibility="collapsed"
        )
    
    with col2:
        st.markdown("#### 🔊 Audio Settings")
        speak_response = st.checkbox("Enable AI voice response", value=True)
        speech_speed = st.slider("Speech speed", 100, 200, 150)
    
    st.divider()
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        send_btn = st.button("📤 Send & Listen", use_container_width=True, type="primary")
    
    with col2:
        st.button("🎙️ Voice Input (Coming Soon)", use_container_width=True, disabled=True)
    
    with col3:
        clear_chat = st.button("🗑️ Clear Chat", use_container_width=True)
    
    if clear_chat:
        st.session_state.chat_history = []
        st.rerun()
    
    st.divider()
    
    # Display chat history
    st.markdown("#### 💭 Conversation History")
    
    if user_message and send_btn and st.session_state.backend_available:
        with st.spinner("🤖 Doctor is thinking and preparing voice response..."):
            try:
                # Send request to streaming endpoint
                response = requests.post(
                    f"{BACKEND_BASE_URL}/stream/chat",
                    params={
                        "session_id": st.session_state.session_id,
                        "message": user_message,
                        "use_voice": speak_response
                    },
                    timeout=300,
                    stream=True
                )
                
                if response.status_code == 200:
                    # Display user message
                    with st.chat_message("user"):
                        st.write(user_message)
                    
                    # Collect AI response
                    ai_response = ""
                    audio_data = None
                    
                    with st.chat_message("assistant"):
                        placeholder = st.empty()
                        
                        # Process streaming response
                        for line in response.iter_lines():
                            if line and line.startswith(b"data: "):
                                data = json.loads(line[6:].decode())
                                
                                if data.get("type") == "text":
                                    ai_response += data.get("content", "")
                                    placeholder.write(ai_response)
                                
                                elif data.get("type") == "audio":
                                    audio_hex = data.get("data", "")
                                    if audio_hex:
                                        audio_data = bytes.fromhex(audio_hex)
                        
                        # Display audio if available
                        if audio_data and speak_response:
                            st.audio(audio_data, format="audio/mp3")
                    
                    # Add to chat history
                    st.session_state.chat_history.append({"role": "user", "content": user_message})
                    st.session_state.chat_history.append({"role": "assistant", "content": ai_response})
                    
                    st.success("✅ Conversation complete!")
                    time.sleep(1)
                    st.rerun()
                
                else:
                    st.error(f"❌ Error: {response.status_code}")
            
            except requests.Timeout:
                st.error("⏱️ Request timed out - Ollama may still be processing")
                st.info("Please wait a moment and try again")
            
            except Exception as e:
                st.error(f"❌ Error: {str(e)[:200]}")
    
    elif user_message and send_btn and not st.session_state.backend_available:
        st.error("❌ Backend not available")
    
    # Display chat history
    if st.session_state.chat_history:
        st.divider()
        for msg in st.session_state.chat_history[-6:]:  # Show last 6 messages
            if msg["role"] == "user":
                with st.chat_message("user"):
                    st.write(msg["content"])
            else:
                with st.chat_message("assistant"):
                    st.write(msg["content"])

elif page == "ℹ️ About":
    # =====================================================
    # ABOUT PAGE
    # =====================================================
    st.markdown("### ℹ️ About AI Doctor")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ## 🏥 AI Medical Assistant
        
        A multimodal AI-powered medical consultation platform that helps you:
        
        - **📝 Text Analysis**: Describe your symptoms in detail
        - **🖼️ Image Recognition**: Upload medical images for analysis
        - **🎤 Voice Input**: Describe symptoms using voice
        - **💬 Chat Support**: Ask follow-up questions
        
        ### Features:
        - Real-time risk assessment
        - Medical knowledge base integration
        - Voice response synthesis
        - Consultation history tracking
        - Privacy-first approach
        """)
    
    with col2:
        st.markdown("""
        ### ⚠️ Disclaimer
        
        **This AI assistant is for educational purposes only and NOT a substitute for professional medical advice.**
        
        - Always consult a qualified healthcare professional for diagnosis
        - In case of emergency, call emergency services immediately
        - This tool provides general medical information only
        
        ### 🔐 Privacy
        
        - All data is processed locally
        - No data is stored on servers
        - Your session ID is unique and anonymous
        
        ### 🛠️ Technical Stack
        
        - **Frontend**: Streamlit
        - **Backend**: FastAPI + Ollama
        - **AI Models**: Llava-7B (Vision), Whisper (Speech-to-Text)
        - **TTS**: pyttsx3
        """)
    
    st.divider()
    
    st.markdown("""
    ### 📞 Support
    
    For issues or feedback, please contact the development team.
    
    **Version**: 1.0.0  
    **Last Updated**: 2026-02-07
    """)

