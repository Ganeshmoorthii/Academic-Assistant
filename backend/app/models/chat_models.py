"""
Pydantic request/response schemas for the /chat endpoint.
"""

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    query: str = Field(..., min_length=1, description="The user's question")
    n_results: int = Field(5, ge=1, le=20, description="How many context chunks to retrieve")


class Source(BaseModel):
    semester: int | None = None
    subject_code: str | None = None
    type: str | None = None
    estimated: bool | None = None


class ChatResponse(BaseModel):
    answer: str
    sources: list[Source]
