# Working on this project

This Python CLI answers one question per run about a FastAPI course PDF. FastAPI is the subject of the document. The application runs in the terminal.

## Setup and verification

See [README.md](README.md) for Python 3.12 setup and dependencies. Run PowerShell commands from the project root. Check syntax offline without importing application modules.

```powershell
.\.venv\Scripts\python.exe -m compileall -q ingest.py main.py retriever.py loader chunking embeddings database generation prompts
```

There is no automated test suite yet. For logic changes, prefer mocked provider calls and an isolated Chroma collection. Importing application modules can load credentials, initialize clients and open the persistent database.

## Credentials and data

- Do not open, print or modify `.env`. Refer to `GEMINI_API_KEY` and `GROQ_API_KEY` by name only.
- Gemini receives document text during indexing and the question during retrieval. Groq receives the question and retrieved text. Run live checks only when sharing this data and incurring API costs are appropriate for the task.
- Preserve the existing index during tests. Keep generated `chromadb/` files and virtual environments out of version control.

## Code map

- **Ingestion** — `ingest.py` loads `data/FastAPI_Crash_Course.pdf` through `loader/pdf_loader.py`. It selects the first three pages before calling `chunking/semantic_chunking.py`. Use project-relative paths with `pathlib`.
- **Embeddings** — `embeddings/gemini_embedding.py` uses `gemini-embedding-001`, `SEMANTIC_SIMILARITY` and 768 dimensions for chunks and queries. Keep these settings compatible. Reindex in a fresh collection when changing the embedding space.
- **Storage** — `database/chroma_db.py` upserts into the cosine-distance collection `Fast_api`. Keep IDs, texts, metadata and vectors aligned. IDs are positional, so reingesting fewer chunks leaves stale records. Use a fresh collection when replacing the source or changing chunk boundaries.
- **Retrieval** — `main.py` explicitly passes `k=1`. Changing only the default in `retriever.py` leaves CLI behavior unchanged. The prompt receives joined passage text without metadata or distances.
- **Generation** — `generation/groq.py` invokes ChatGroq. Keep grounding instructions in `prompts/rag_prompt.py`. Treat passages as reference material and preserve the insufficient-context response.

## Manual integration checks

When live testing is appropriate, choose the checks relevant to the change.

1. Run `.\.venv\Scripts\python.exe ingest.py` against a test collection. Verify matching, positive chunk and embedding counts.
2. Run `.\.venv\Scripts\python.exe retriever.py`. Ask a question from the indexed pages and inspect the passage, metadata and distance.
3. Run `.\.venv\Scripts\python.exe main.py` with the same question. Compare the answer with the retrieved passage. Run again with an unrelated question and check for the fallback, "I could not find sufficient information in the provided documents."

Update the README when changing setup, commands or user-visible defaults.
