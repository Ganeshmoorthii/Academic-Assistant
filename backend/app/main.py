from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import OPENROUTER_MODEL
from app.routes.health import router as health_router
from app.routes.chat import router as chat_router

app = FastAPI(title="Academic AI Assistant")

# Angular dev server runs on a different port (4200) than FastAPI (8000),
# so the browser needs explicit CORS permission to call this API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "message": "Academic AI Assistant API is running",
        "model": OPENROUTER_MODEL
    }


app.include_router(health_router)
app.include_router(chat_router)
