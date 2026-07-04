"""
Top-level RAG orchestrator: question in, grounded answer out.

This is the only module the FastAPI route needs to talk to -- it hides
retrieval, prompt building, and the LLM call behind one function.
"""

from app.services.retrieval_service import retrieve_context
from app.services.prompt_builder import build_messages
from app.services.llm_service import generate_answer


def answer_question(query: str, n_results: int = 5):
    context_docs = retrieve_context(query, n_results=n_results)
    messages = build_messages(query, context_docs)
    answer = generate_answer(messages)

    sources = [doc["metadata"] for doc in context_docs]

    return {
        "answer": answer,
        "sources": sources,
    }


if __name__ == "__main__":
    # python -m app.services.rag_service
    result = answer_question("What grade did I get in Data Structures?")
    print(result["answer"])
    print("\nSources:")
    for src in result["sources"]:
        print(" -", src)
