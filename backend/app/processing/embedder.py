"""
Phase 3 entry point.

Run with:
    python -m app.processing.embedder

Loads Phase 2 documents, embeds them, and stores them in the
persistent ChromaDB collection.
"""

from app.loaders.json_loader import load_documents
from app.processing.embedding_model import embed_texts, embed_query
from app.database.chroma_client import get_collection


def ingest():
    documents = load_documents()
    print(f"Loaded {len(documents)} documents")

    texts = [doc["text"] for doc in documents]
    ids = [doc["id"] for doc in documents]
    metadatas = [doc["metadata"] for doc in documents]

    print("Generating embeddings...")
    embeddings = embed_texts(texts)

    print("Creating collection...")
    collection = get_collection()

    # upsert (not add) so re-running this script is safe and just
    # refreshes existing records instead of erroring on duplicate ids
    collection.upsert(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas,
    )

    print(f"Inserted {len(documents)} documents")
    print(f"Collection count: {collection.count()}")

    return collection


def test_search(collection, query, n_results=3):
    print(f"\nTest query: {query!r}")
    query_embedding = embed_query(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
    )

    for doc in results["documents"][0]:
        print("---")
        print(doc)


if __name__ == "__main__":
    collection = ingest()
    test_search(collection, "What grade did I get in Data Structures?")
