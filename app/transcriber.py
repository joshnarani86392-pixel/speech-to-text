import os
import tempfile
import threading

from faster_whisper import WhisperModel

# "small" is a good balance for Hindi + English. If it's too slow, set WHISPER_MODEL=base
MODEL_SIZE = os.getenv("WHISPER_MODEL", "small")

_model = None
_lock = threading.Lock()


def get_model():
    global _model
    with _lock:
        if _model is None:
            _model = WhisperModel(MODEL_SIZE, device="cpu", compute_type="int8")
        return _model


def transcribe_bytes(audio_bytes: bytes, language=None):
    """Transcribe one audio segment. language=None means auto-detect."""
    with tempfile.NamedTemporaryFile(suffix=".webm", delete=False) as f:
        f.write(audio_bytes)
        path = f.name
    try:
        model = get_model()
        segments, info = model.transcribe(
            path, language=language, beam_size=1, vad_filter=True
        )
        text = " ".join(s.text.strip() for s in segments).strip()
        return text, info.language
    finally:
        os.remove(path)