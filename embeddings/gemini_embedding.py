import os 
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types
from chunking.semantic_chunking import chunking
from loader.pdf_loader import loader


PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")

api_key=os.getenv("GEMINI_API_KEY")
if not api_key:
    RuntimeError("check the api key")
    
client= genai.Client(api_key=api_key)

def embed_chunk(chunks):
    
    texts = [doc.page_content for doc in chunks]
    
    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=texts,
        config=types.EmbedContentConfig(task_type="SEMANTIC_SIMILARITY",output_dimensionality=768)
    )
    return [embedding.values for embedding in result.embeddings]

def query_embed(query):
    
    response= client.models.embed_content(
        model="gemini-embedding-001",
        contents=query,
        config=types.EmbedContentConfig(task_type="SEMANTIC_SIMILARITY",output_dimensionality=768))
    return response.embeddings[0].values

if __name__=="__main__":
    documents = loader(str(PROJECT_ROOT / "data" / "FastAPI_Crash_Course.pdf"))

    chunks = chunking(documents)

    embeddings = embed_chunk(chunks)

    print("Total chunks:", len(chunks))
    print("Total embeddings:", len(embeddings))