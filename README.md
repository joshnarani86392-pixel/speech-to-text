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
- `WHISPER_MODEL`: `tiny`, `base` or `small` (default `small` locally, `tiny` in the Docker deployment)

## Deployment

Deployed on Render using the Dockerfile, with a Neon PostgreSQL database.

- The free instance sleeps when idle, so the first visit after a while can take about a minute to load.
- The deployment uses the `tiny` Whisper model because of free-tier memory limits, so Hindi accuracy is lower than with `small`.

## Known limitations

- Audio is cut into 5-second segments, so a word can be split at a boundary.
- Mixed Hindi + English accuracy depends on the model size; choosing "Hindi" in the dropdown usually works better than auto-detect.