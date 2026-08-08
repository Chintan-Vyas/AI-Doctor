# AI-Doctor Startup Guide - Clean Environment Setup

## ✅ Proper Setup (Using Only VENV)

### Step 1: Deactivate Conda Base Environment
Open PowerShell and run:
```powershell
conda deactivate
```

### Step 2: Activate Project VENV Only
```powershell
cd c:\Users\vyasc\OneDrive\Desktop\AI-Doctor
.\venv\Scripts\Activate.ps1
```

You should see `(venv)` in the prompt, NOT `(base)`.

### Step 3: Start Services (In Separate Terminals)

**Terminal 1 - Ollama LLM Engine:**
```powershell
.\venv\Scripts\Activate.ps1
ollama run llava:7b
```

**Terminal 2 - Backend Server:**
```powershell
cd backend
.\..\..\venv\Scripts\Activate.ps1
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

**Terminal 3 - Frontend App:**
```powershell
.\venv\Scripts\Activate.ps1
python -m streamlit run frontend/streamlit_app.py
```

### Step 4: Access Application
- **Frontend:** http://localhost:8501
- **Backend API Docs:** http://127.0.0.1:8000/docs

---

## ⚠️ Removing Conda Base Environment (Optional)

If you want to completely remove the Anaconda base environment from this project:

```powershell
# Check installed conda environments
conda env list

# Remove base (if needed) - NOT recommended unless you want to uninstall Anaconda entirely
# conda remove -n base --all
```

**Recommended:** Just always run `conda deactivate` before using the project.

---

## Environment Verification

To verify you're using the correct environment:
```powershell
python --version
pip list | findstr numpy
```

Should show Python 3.11.4 and numpy 1.24.0+
