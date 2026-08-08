@echo off
REM AI Doctor - Frontend UI (VENV ONLY)

echo Activating venv...
call c:\Users\vyasc\OneDrive\Desktop\AI-Doctor\venv\Scripts\activate.bat

echo Starting Streamlit Frontend on http://localhost:8501
cd /d c:\Users\vyasc\OneDrive\Desktop\AI-Doctor
python -m streamlit run frontend/streamlit_app.py

pause
