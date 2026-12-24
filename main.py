from retriever import retriever_document, prepare_context
from generation.groq import generate_answer


def main():

    query = input("Enter your question: ")

    # Step 1: Retrieve relevant chunks
    results = retriever_document(query, k=1)

    # Step 2: Prepare context
    context = prepare_context(results)

    # Step 3: Generate answer
    answer = generate_answer(query, context)

    print("\nAnswer:")
    print(answer)


if __name__ == "__main__":
    main()