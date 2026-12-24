import chromadb
from embeddings.gemini_embedding import embed_chunk
from pathlib import Path

project_root = Path(__file__).resolve().parents[1]
client = chromadb.PersistentClient(path=str(project_root / "chromadb"))
collection = client.get_or_create_collection(name="Fast_api",
embedding_function=None, configuration={"hnsw": {"space": "cosine"}},
)

def store_embed(chunks, embeddings):
    if len(chunks)!= len(embeddings):
        raise ValueError("chunks and embeddings length was mismatch")
    
    documents= [doc.page_content for doc in chunks]
    
    methadata= [doc.metadata for doc in chunks]
    
    ids= [f"chunk {i}" for i in range(len(chunks))]
    
    collection.upsert(
        ids=ids,
        documents= documents,
        embeddings=embeddings,
        metadatas=methadata
    )
    
    return collection