"""
Loads the sentence-transformers embedding model once and exposes it
for reuse across ingestion (Phase 3) and retrieval (Phase 4).
"""

from sentence_transformers import SentenceTransformer

_MODEL_NAME = "all-MiniLM-L6-v2"
_model = None


def get_model():
    """Lazily load and cache the embedding model (singleton)."""
    global _model
    if _model is None:
        _model = SentenceTransformer(_MODEL_NAME)
    return _model


def embed_texts(texts):
    """Embed a list of strings, returns a list of vectors."""
    return get_model().encode(texts).tolist()


def embed_query(text):
    """Embed a single query string, returns one vector."""
    return get_model().encode(text).tolist()
