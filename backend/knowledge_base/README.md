# Knowledge Base

## Overview

The `knowledge_base` directory serves as the primary storage for documents and data sources used by the Academic AI Assistant. This folder contains curriculum materials, educational resources, and academic documents that are processed and indexed for retrieval-augmented generation (RAG).

## Purpose

- Store source documents for the RAG pipeline
- Maintain curriculum data and educational materials
- Organize documents for ingestion into ChromaDB
- Support semantic search and question-answering capabilities

## Directory Structure

```
knowledge_base/
├── README.md                 # This file
├── curriculum/              # Curriculum and course materials
├── resources/               # General educational resources
└── documents/              # Additional academic documents
```

## Supported File Formats

- **PDF** (.pdf) - Primary format for academic papers and textbooks
- **Text** (.txt) - Plain text documents
- **JSON** (.json) - Structured data (curriculum, course info)
- **Markdown** (.md) - Documentation and notes

## Data Processing Pipeline

### 1. Document Upload
Place documents in the appropriate subdirectories:
- Academic papers → `documents/`
- Course curricula → `curriculum/`
- General resources → `resources/`

### 2. Ingestion
Documents are processed through the ingestion pipeline:
```
Raw Document → PDF/Text Extraction → Chunking → Embedding → ChromaDB
```

### 3. Retrieval
When users query, the system:
1. Converts query to embedding
2. Searches ChromaDB for similar chunks
3. Returns relevant context for LLM

## Usage

### Adding New Documents

1. **Copy documents** to the appropriate subdirectory
2. **Run ingestion**:
   ```bash
   python -m app.ingestion.ingest
   ```
3. **Verify** documents are indexed in ChromaDB

### Checking Ingested Data

```bash
# View ChromaDB collections
python -c "from app.database import chroma_client; print(chroma_client.list_collections())"
```

## Configuration

- **Chunking Strategy**: Documents are split into overlapping chunks for context preservation
- **Embedding Model**: Uses OpenRouter API via Nemotron-3 Ultra 550B
- **Vector Store**: ChromaDB (persisted in `backend/chroma_db/`)

## Best Practices

✅ **Do**
- Organize documents by category (curriculum, resources, etc.)
- Use clear, descriptive file names
- Include metadata in JSON documents
- Regularly backup the knowledge base

❌ **Don't**
- Store large binary files (>100MB)
- Duplicate content unnecessarily
- Modify files while ingestion is running
- Use special characters in filenames

## Maintenance

### Clearing ChromaDB (if needed)
```bash
python -c "from app.database import chroma_client; chroma_client.reset()"
```

### Re-ingesting All Documents
```bash
# Delete current ChromaDB
rm -r backend/chroma_db/

# Re-run ingestion
python -m app.ingestion.ingest
```

## Related Files

- [Ingestion Pipeline](../app/ingestion/ingest.py)
- [Document Chunker](../app/ingestion/chunker.py)
- [RAG Service](../app/services/rag_service.py)
- [PDF Loader](../app/utils/pdf_loader.py)

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Documents not retrieved | Run ingestion again, check ChromaDB status |
| Slow queries | Reduce chunk size or optimize embedding model |
| Memory errors | Process documents in smaller batches |
| Encoding errors | Ensure all text files are UTF-8 encoded |

## Notes

- The knowledge base is built on ChromaDB for efficient vector similarity search
- OpenRouter API handles embeddings and LLM inference
- All interactions are stateless; real-time updates don't require service restart
