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

> For production, point OLLAMA_HOST to a reachable Ollama instance or a managed Ollama service.
