"""
Vector search over the ChromaDB collection built in Phase 3.

This module knows nothing about prompts or the LLM -- its only job is:
take a question, return the most relevant academic records.
"""

from app.database.chroma_client import get_collection
from app.processing.embedding_model import embed_query


def retrieve_context(query: str, n_results: int = 5):
    """
    Embed the query and fetch the closest matching documents from Chroma.

    Returns a list of dicts: {"text": str, "metadata": dict, "distance": float}
    """
    collection = get_collection()
    query_embedding = embed_query(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
    )

    texts = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    return [
        {"text": text, "metadata": metadata, "distance": distance}
        for text, metadata, distance in zip(texts, metadatas, distances)
    ]


if __name__ == "__main__":
    # python -m app.services.retrieval_service
    matches = retrieve_context("What is my CGPA in semester 6?")
    for match in matches:
        print(f"[{match['distance']:.4f}] {match['text'][:60]}...")
