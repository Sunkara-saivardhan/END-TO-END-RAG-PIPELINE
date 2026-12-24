import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_experimental.text_splitter import SemanticChunker
from langchain_ollama import OllamaEmbeddings
from loader.pdf_loader import loader

PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("Set GEMINI_API in your .env file.")

def chunking(documents):
    embeddings= OllamaEmbeddings(
        model="nomic-embed-text",
    )
    
    splitter= SemanticChunker(
        embeddings
    )
    
    chunk= splitter.split_documents(documents)
    return chunk

if __name__=="__main__":
    documents= loader(r"C:\Users\user\OneDrive\Desktop\RAG-END TO END PROJECT\data\FastAPI_Crash_Course.pdf")
    
    chunks=chunking(documents)
    
    for i, doc in enumerate(chunks, 1):
        print(f"\n--- Chunk {i} (Page {doc.metadata['page_label']}) ---")
        print(doc.page_content)