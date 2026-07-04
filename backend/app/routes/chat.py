"""
POST /chat -- the single endpoint the Angular frontend talks to.
"""

from fastapi import APIRouter, HTTPException

from app.models.chat_models import ChatRequest, ChatResponse
from app.services.rag_service import answer_question

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("/", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        result = answer_question(request.query, n_results=request.n_results)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Failed to generate answer: {exc}")

    return ChatResponse(answer=result["answer"], sources=result["sources"])
