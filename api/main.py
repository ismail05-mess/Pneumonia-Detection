
from fastapi import FastAPI

app = FastAPI(
    title="Pneumonia Detection API",
    description="API expérimentale de détection de pneumonie",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Bienvenue sur Pneumonia Detection API"
    }


@app.get("/health")
def health():
    return {
        "status": "ok"
    }
