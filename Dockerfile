FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Download the Whisper model at build time so the first request is fast
ENV HF_HOME=/app/hf_cache
ENV WHISPER_MODEL=base
RUN python -c "from faster_whisper import WhisperModel; WhisperModel('base', device='cpu', compute_type='int8')" \
    && chmod -R 777 /app/hf_cache

COPY app ./app

# Hugging Face Spaces uses port 7860; other hosts set PORT themselves
CMD uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-7860}