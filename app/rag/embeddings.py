from langchain_ollama import OllamaEmbeddings


embeddings_model = OllamaEmbeddings(
    model="nomic-embed-text"
)


def create_embeddings(texts):
    return embeddings_model.embed_documents(texts)


def create_query_embedding(text):
    return embeddings_model.embed_query(text)


if __name__ == "__main__":
    test_text = "Customers can request a refund within 30 days."

    vector = create_query_embedding(test_text)

    print("Embedding created successfully!")
    print("Vector dimensions:", len(vector))
    print("First 10 values:", vector[:10])
