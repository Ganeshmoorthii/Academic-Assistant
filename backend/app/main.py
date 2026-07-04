from fastapi import FastAPI

app = FastAPI(title="Academic AI Assistant")


@app.get("/")
def root():
    return {
        "message": "Academic AI Assistant API is running"
    }
