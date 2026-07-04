from fastapi import FastAPI
from app.config import OPENROUTER_MODEL
from app.routes.health import router as health_router

app = FastAPI(title="Academic AI Assistant")


@app.get("/")
def root():
    return {
        "message": "Academic AI Assistant API is running",
        "model": OPENROUTER_MODEL
    }


app.include_router(health_router)