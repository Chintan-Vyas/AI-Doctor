# Deployment Guide

## Option 1: Docker Compose (recommended for local/cloud containers)

1. Copy the environment template:
   ```powershell
   copy .env.example .env
   ```
2. Start the full stack:
   ```powershell
   docker compose up --build
   ```
3. Pull the required model once the Ollama container is up:
   ```powershell
   docker compose exec ollama ollama pull llava:7b
   ```
4. Open:
   - Frontend: http://localhost:8501
   - Backend API: http://localhost:8000/docs

## Option 2: Cloud deployment

- Deploy the backend container using the Dockerfile.
- Deploy the frontend container using the Dockerfile.
- Set the following environment variables:
  - BACKEND_URL for the frontend
  - OLLAMA_HOST for the backend
  - CORS_ORIGINS for browser access

### Ollama on Render
If you deploy Ollama as a separate Render service, set the Ollama service to bind to Render's port via:
- `OLLAMA_HOST=0.0.0.0:${PORT:-11434}`

Then point the backend at the public Ollama URL, for example:
- `https://ai-doctor-ollama.onrender.com`

If your frontend gets an auto-generated Render URL (for example `https://ai-doctor-3-q66o.onrender.com`), set the backend `CORS_ORIGINS` environment variable to `*` or to the actual frontend URL.

> For production, point `OLLAMA_HOST` to a reachable Ollama instance or a managed Ollama service.
