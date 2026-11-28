from fastapi import FastAPI

app = FastAPI(title="Speech to Text")


@app.get("/")
def home():
    return {"message": "Speech to Text service is running"}


@app.get("/health")
def health():
    return {"status": "ok"}