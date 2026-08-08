import sys
import os

# Ensure the backend directory is on sys.path so `import app` works
backend_dir = os.path.dirname(os.path.abspath(__file__))
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

# Import the app to validate imports
from app.main import app

print("OK")
