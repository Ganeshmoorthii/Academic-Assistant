from fastapi import FastAPI
from app.config import OPENROUTER_API_KEY

app = FastAPI(title="Academic AI Assistant")


@app.get("/")
def root():
    return {
        print(OPENROUTER_API_KEY[:15] + "...")
    }
