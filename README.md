# Ask a FastAPI PDF

A command-line retrieval-augmented generation (RAG) app that answers one question per run using passages from [FastAPI Crash Course](data/FastAPI_Crash_Course.pdf). It stores the index locally in Chroma and uses Gemini for embeddings and Groq for answer generation.

**By default, only the first three pages are indexed.** Each question retrieves one chunk. If an answer appears later in the PDF, expand the page range and rebuild the index before asking again.

## Quick start on Windows

Run these PowerShell commands from the project root. Use Python 3.12 with the Windows Python launcher and an internet connection. The package versions below come from the project's local environment.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install chromadb==1.5.9 google-genai==3.12.0 langchain-community==0.4.2 langchain-core==1.9.6 langchain-experimental==0.4.2 langchain-google-genai==4.6.0 langchain-groq==1.2.1 pypdf==7.4.2 python-dotenv==1.2.4
```

Create or update the project-root `.env` file with your own credentials. Leave existing values in place if already configured.

```dotenv
GEMINI_API_KEY=<your Gemini API key>
GROQ_API_KEY=<your Groq API key>
```

Keep `.env` private. Gemini receives PDF text during indexing and the question during retrieval. Groq receives the question and retrieved text during answer generation. Use documents you can share with those providers. API usage may incur charges.

### 1. Build the index

```powershell
.\.venv\Scripts\python.exe ingest.py
```

Check that the chunk and embedding counts match and are greater than zero. The script also prints the total number of stored documents. Chroma persists the collection under `chromadb/`, so you can reuse it across questions.

### 2. Ask a question

```powershell
.\.venv\Scripts\python.exe main.py
```

At the prompt, try `What is FastAPI?`. Run the command again for another question. The prompt asks the model to rely only on the retrieved text and to say when it lacks enough information.

### 3. Inspect retrieval

```powershell
.\.venv\Scripts\python.exe retriever.py
```

Enter the same question to see the retrieved passage, PDF metadata and cosine distance without calling Groq. Lower distances indicate closer matches. Use this to check whether the answer was available to the model.

## How it works

| Stage | Implementation | Behavior |
| --- | --- | --- |
| Load | [PDF loader](loader/pdf_loader.py) | PyPDFLoader extracts page text and metadata. |
| Split | [Semantic chunking](chunking/semantic_chunking.py) | LangChain's SemanticChunker uses Gemini embeddings to find shifts in meaning within each selected page. |
| Embed | [Gemini embeddings](embeddings/gemini_embedding.py) | Both chunks and questions use `gemini-embedding-001` with `SEMANTIC_SIMILARITY` and 768 dimensions. |
| Store | [Chroma database](database/chroma_db.py) | The `Fast_api` collection stores text, vectors and metadata using cosine distance. |
| Retrieve | [Retriever](retriever.py) | Chroma returns the nearest chunks. Their text is joined into a single context string. |
| Answer | [Prompt](prompts/rag_prompt.py) and [Groq client](generation/groq.py) | ChatGroq runs `openai/gpt-oss-20b` at temperature 0.2. Only the answer is printed. |

## Adjust coverage and retrieval

- **Index the full PDF.** In [ingest.py](ingest.py), change `chunking(documents[:3])` to `chunking(documents)` and rerun ingestion. The embedding function sends all chunks in one request, so larger inputs may require batching.
- **Retrieve more passages.** In [main.py](main.py), change `retriever_document(query, k=1)` to `retriever_document(query, k=3)` if the collection has at least three chunks. This change takes effect without reindexing.
- **Switch documents.** Update the PDF path in [ingest.py](ingest.py) and choose a fresh collection name in [database/chroma_db.py](database/chroma_db.py) before ingesting. The script reuses IDs such as `chunk 0` and leaves unmatched old IDs in place. A fresh collection prevents stale results. For another subject, also update the FastAPI-specific system prompt.

## Troubleshooting

- If the chunker reports a missing `GEMINI_API`, check `GEMINI_API_KEY` in the root `.env`. The error message abbreviates the variable name.
- If retrieval returns no text, run ingestion first and check the stored count. Both commands must use the same collection name.
- If the answer lacks supporting detail, inspect the retrieved text first. Expand the page range if the topic is missing from the index, or increase `k` if the explanation spans several chunks.
