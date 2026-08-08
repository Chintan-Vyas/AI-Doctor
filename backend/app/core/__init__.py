"""Core config and shared logic."""
import os

# Backend root (parent of app/)
BACKEND_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Uploads directory: backend/data/uploads/
UPLOADS_DIR = os.path.join(BACKEND_ROOT, "data", "uploads")

# Audio directory: backend/data/audio/
AUDIO_DIR = os.path.join(BACKEND_ROOT, "data", "audio")
