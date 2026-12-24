from database.chroma_db import collection
from embeddings.gemini_embedding import query_embed

def retriever_document(query,k=1):
    
    query_embedding= query_embed(query)
    
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=k,
        include=["documents", "metadatas", "distances"]
    )
    
    return results

def prepare_context(results):

    documents = results["documents"][0]

    context = "\n\n".join(documents)

    return context

if __name__=="__main__":
    query = input("Enter your question: ")

    results = retriever_document(query)
    context = prepare_context(results)

    print(context)

    for i, document in enumerate(results["documents"][0]):

        print(f"\nResult {i + 1}")
        print("Document:", document)
        print("Metadata:", results["metadatas"][0][i])
        print("Distance:", results["distances"][0][i])