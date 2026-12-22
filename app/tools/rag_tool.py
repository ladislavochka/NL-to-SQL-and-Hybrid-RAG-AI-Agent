from langchain_ollama import ChatOllama

from app.rag.hybrid_search import hybrid_search


llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)


def run_rag_query(question: str):
    documents = hybrid_search(question, top_k=5)

    if not documents:
        return {
            "answer": "No relevant documents were found.",
            "sources": []
        }

    context = "\n\n".join(
        [
            f"Source: {doc['source']}\n"
            f"Content: {doc['content']}"
            for doc in documents
        ]
    )

    prompt = f"""
    You are a company knowledge assistant.

    Answer the question using only the provided documents.

    Question:
    {question}

    Retrieved documents:
    {context}

    Rules:
    - Do not invent information.
    - If the documents do not contain the answer, say so.
    - Answer in English.
    - Be concise.
    """

    response = llm.invoke(prompt)

    sources = [
        {
            "document": doc["source"],
            "chunk_id": doc["chunk_id"],
            "score": doc["rrf_score"]
        }
        for doc in documents
    ]

    return {
        "answer": response.content.strip(),
        "sources": sources
    }


if __name__ == "__main__":
    result = run_rag_query(
        "How many days do customers have to request a refund?"
    )

    print("\nANSWER:")
    print(result["answer"])

    print("\nSOURCES:")
    for source in result["sources"]:
        print(source)
