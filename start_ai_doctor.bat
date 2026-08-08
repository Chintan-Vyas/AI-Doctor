@echo off
REM AI Doctor - Quick Start Script for Windows

echo.
echo ================================
echo   AI Doctor - Medical Assistant
echo ================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python not found. Please install Python 3.11+
    exit /b 1
)

echo [1/5] Activating virtual environment...
call venv\Scripts\activate.bat

echo [2/5] Installing/updating dependencies...
pip install -r requirements.txt -q

echo.
echo ================================
echo   Starting AI Doctor Services
echo ================================
echo.
echo IMPORTANT: Open 3 separate PowerShell windows and run:
echo.
echo Terminal 1 - LLM Engine:
echo   ollama run llava:7b
echo.
echo Terminal 2 - Backend Server:
echo   cd backend
echo   uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
echo.
echo Terminal 3 - Frontend App:
echo   streamlit run frontend/streamlit_app.py
echo.
echo Then visit: http://localhost:8501
echo.
echo ================================
echo.
pause
