@echo off
REM AI Doctor - Backend Server (VENV ONLY)

echo Activating venv...
call c:\Users\vyasc\OneDrive\Desktop\AI-Doctor\venv\Scripts\activate.bat

echo Starting FastAPI Backend on http://127.0.0.1:8000
cd /d c:\Users\vyasc\OneDrive\Desktop\AI-Doctor\backend
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload

pause
