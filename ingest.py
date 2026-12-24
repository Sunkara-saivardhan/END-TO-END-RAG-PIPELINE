from pathlib import Path
from loader.pdf_loader import loader
from chunking.semantic_chunking import chunking
from embeddings.gemini_embedding import embed_chunk
from database.chroma_db import store_embed

PROJECT_ROOT = Path(__file__).resolve().parent

def main():
    
    documents= loader( str(PROJECT_ROOT / "data" / "FastAPI_Crash_Course.pdf"))
    
    chunks= chunking(documents)
    print("total chunks", len(chunks))
    
    embeddings= embed_chunk(chunks)
    print("total embeddings", len(embeddings))
    
    collection= store_embed(chunks, embeddings)
    
    print("Documents stored successfully")
    print("Total stored documents:", collection.count())
    
if __name__=="__main__":
    main()
