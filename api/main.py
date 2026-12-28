
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(
    title="Pneumonia Detection API",
    description="API expérimentale de détection de pneumonie",
    version="1.0.0"
)


@app.get("/", response_class=HTMLResponse)
def home():
    return Path(__file__).with_name("index.html").read_text(encoding="utf-8")


@app.get("/health")
def health():
    return {
        "status": "ok"
    }
