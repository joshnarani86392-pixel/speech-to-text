---
title: Speech to Text
sdk: docker
app_port: 7860
---

# Speech to Text

Real-time multilingual (Hindi + English) speech-to-text web app.

- **Backend:** Python, FastAPI
- **Database:** PostgreSQL (SQLite locally), via SQLAlchemy
- **Speech-to-text:** faster-whisper (open source), audio sent from the browser over a WebSocket
- **Dashboard:** view, add, edit and delete transcriptions

**Live app:** [add your link here]

## Run locally

    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    uvicorn app.main:app --reload

Open http://127.0.0.1:8000

## Configuration

- `DATABASE_URL`: PostgreSQL connection string (defaults to local SQLite)
- `WHISPER_MODEL`: `tiny`, `base` or `small` (default `base` in Docker)

## Known limitations

- Audio is cut into 5-second segments, so a word can be split at a boundary.
- Mixed Hindi + English accuracy depends on the model size; choosing "Hindi" in the dropdown usually works better than auto-detect.