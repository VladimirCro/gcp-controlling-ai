# GCP Controlling AI

Local development in WSL, production deploy to Cloud Run.
Backend: FastAPI + Vertex AI (Gemini) + BigQuery + Vector Search.

## Quickstart
1) Create venv + install deps
2) cp .env.example .env and set values
3) uvicorn app.main:app --reload --host 0.0.0.0 --port 8080
