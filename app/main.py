import os
from typing import List

from fastapi import Depends, FastAPI, HTTPException, WebSocket, WebSocketDisconnect
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from starlette.concurrency import run_in_threadpool

from . import models, schemas
from .database import Base, engine, get_db
from .transcriber import transcribe_bytes

from fastapi import WebSocket, WebSocketDisconnect
from starlette.concurrency import run_in_threadpool

from .transcriber import transcribe_bytes

# Creates the table if it doesn't exist yet
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Speech to Text")


STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(os.path.join(STATIC_DIR, "index.html"))


@app.get("/health")
def health():
    return {"status": "ok"}


# CREATE
@app.post("/api/transcriptions", response_model=schemas.TranscriptionOut, status_code=201)
def create_transcription(data: schemas.TranscriptionCreate, db: Session = Depends(get_db)):
    item = models.Transcription(text=data.text, language=data.language)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


# READ (list)
@app.get("/api/transcriptions", response_model=List[schemas.TranscriptionOut])
def list_transcriptions(db: Session = Depends(get_db)):
    return db.query(models.Transcription).order_by(models.Transcription.id.desc()).all()


# READ (one)
@app.get("/api/transcriptions/{item_id}", response_model=schemas.TranscriptionOut)
def get_transcription(item_id: int, db: Session = Depends(get_db)):
    item = db.get(models.Transcription, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Transcription not found")
    return item


# UPDATE
@app.put("/api/transcriptions/{item_id}", response_model=schemas.TranscriptionOut)
def update_transcription(
    item_id: int, data: schemas.TranscriptionUpdate, db: Session = Depends(get_db)
):
    item = db.get(models.Transcription, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Transcription not found")
    if data.text is not None:
        item.text = data.text
    if data.language is not None:
        item.language = data.language
    db.commit()
    db.refresh(item)
    return item


# DELETE
@app.delete("/api/transcriptions/{item_id}", status_code=204)
def delete_transcription(item_id: int, db: Session = Depends(get_db)):
    item = db.get(models.Transcription, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Transcription not found")
    db.delete(item)
    db.commit()


@app.websocket("/ws/transcribe")
async def ws_transcribe(websocket: WebSocket, language: str = "auto"):
    await websocket.accept()
    lang = None if language == "auto" else language
    try:
        while True:
            audio = await websocket.receive_bytes()
            try:
                text, detected = await run_in_threadpool(transcribe_bytes, audio, lang)
                await websocket.send_json({"text": text, "language": detected})
            except Exception as e:
                await websocket.send_json({"error": str(e)})
    except WebSocketDisconnect:
        pass


@app.websocket("/ws/transcribe")
async def ws_transcribe(websocket: WebSocket, language: str = "auto"):
    await websocket.accept()
    lang = None if language == "auto" else language
    try:
        while True:
            audio = await websocket.receive_bytes()
            try:
                text, detected = await run_in_threadpool(transcribe_bytes, audio, lang)
                await websocket.send_json({"text": text, "language": detected})
            except Exception as e:
                await websocket.send_json({"error": str(e)})
    except WebSocketDisconnect:
        pass