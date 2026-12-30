"""Run the offline workspace on loopback with sample data only."""

import os
from pathlib import Path
import secrets

import uvicorn

if __name__ == "__main__":
    os.chdir(Path(__file__).resolve().parent)
    os.environ.update(
        APP_ENV="demo",
        APP_DEBUG="false",
        DEMO_MODE="true",
        DEMO_AUTH_BYPASS="true",
        VECTOR_STORE="memory",
        DATABASE_URL="sqlite:///./data/local_demo.db",
        RAG_SCORE_THRESHOLD="0.15",
        OPENAI_API_KEY="",
        N8N_ENABLED="false",
        SECRET_KEY=secrets.token_hex(32),
    )
    print("Open http://127.0.0.1:8766/workspace after startup. Stop with Ctrl+C.")
    uvicorn.run("backend.main:app", host="127.0.0.1", port=8766)
