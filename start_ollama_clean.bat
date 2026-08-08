@echo off
REM AI Doctor - One-Command Startup (VENV ONLY)
REM This script uses ONLY the project venv, NOT conda base

echo.
echo ========================================
echo   AI Doctor - Clean Environment Setup
echo ========================================
echo.

REM Set Python to use venv
set "PYTHON_EXE=c:\Users\vyasc\OneDrive\Desktop\AI-Doctor\venv\Scripts\python.exe"
set "ACTIVATE_VENV=c:\Users\vyasc\OneDrive\Desktop\AI-Doctor\venv\Scripts\activate.bat"

REM Deactivate conda if active
if exist "%ACTIVATE_VENV%" (
    echo [1/3] Activating VENV environment...
    call "%ACTIVATE_VENV%"
) else (
    echo Error: Virtual environment not found!
    exit /b 1
)

echo.
echo ========================================
echo   MEMORY STATUS
echo ========================================
REM Check available memory
for /f "tokens=2" %%i in ('systeminfo ^| findstr /C:"Available Physical Memory"') do set "AVAIL_MEM=%%i"
echo Available Memory: %AVAIL_MEM%
echo.

echo [2/3] Checking Ollama models...
ollama list

echo.
echo ========================================
echo   System Requirements
echo ========================================
echo - llava:7b requires: 4.3 GB RAM
echo - llama2:latest requires: 3.8 GB RAM
echo - Available: %AVAIL_MEM%
echo.

REM Start Ollama - try llava:7b first
echo [3/3] Starting Ollama LLM Engine...
echo.
echo Starting: ollama run llava:7b
echo (If memory error occurs, will fallback to llama2)
echo.

ollama run llava:7b
if errorlevel 1 (
    echo.
    echo [NOTICE] llava:7b requires more memory than available.
    echo Fallback: Starting llama2:latest (smaller model)
    echo.
    ollama run llama2:latest
)

pause
