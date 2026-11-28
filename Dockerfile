FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Use the small "tiny" model so it fits in a free instance's memory.
# The model is downloaded at build time so the first request is fast.
ENV WHISPER_MODEL=tiny
RUN python -c "from faster_whisper import WhisperModel; WhisperModel('tiny', device='cpu', compute_type='int8')"

COPY app ./app

# Render sets PORT itself
CMD uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-10000}