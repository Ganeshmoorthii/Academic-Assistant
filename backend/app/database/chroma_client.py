"""
Creates a single PersistentClient + collection getter so ingestion
(Phase 3) and retrieval (Phase 4) always point at the same on-disk
ChromaDB store, regardless of the working directory the script is
run from.
"""

from pathlib import Path
import chromadb

# backend/app/processing/chroma_client.py -> backend/chroma_db
CHROMA_PATH = Path(__file__).resolve().parents[2] / "chroma_db"

COLLECTION_NAME = "academic_docs"

_client = None


def get_client():
    global _client
    if _client is None:
        _client = chromadb.PersistentClient(path=str(CHROMA_PATH))
    return _client


def get_collection():
    return get_client().get_or_create_collection(name=COLLECTION_NAME)
