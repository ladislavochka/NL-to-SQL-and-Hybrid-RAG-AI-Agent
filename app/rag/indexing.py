from elasticsearch.helpers import bulk

from app.rag.document_loader import load_documents
from app.rag.chunking import split_documents
from app.rag.embeddings import create_embeddings
from app.rag.elasticsearch_client import es, INDEX_NAME, create_index


def index_documents():
    print("Loading documents...")

    documents = load_documents()

    if not documents:
        print("No documents found.")
        return

    print("Loaded documents:", len(documents))

    print("Splitting documents...")

    chunks = split_documents(documents)

    print("Created chunks:", len(chunks))

    create_index()

    print("Creating embeddings...")

    texts = [
        chunk.page_content
        for chunk in chunks
    ]

    vectors = create_embeddings(texts)

    print("Embeddings created:", len(vectors))

    actions = []

    for chunk, vector in zip(chunks, vectors):
        source = chunk.metadata["source"]
        chunk_id = chunk.metadata["chunk_id"]

        document_id = f"{source}_{chunk_id}"

        actions.append({
            "_index": INDEX_NAME,
            "_id": document_id,
            "_source": {
                "content": chunk.page_content,
                "source": source,
                "file_type": chunk.metadata["file_type"],
                "chunk_id": chunk_id,
                "embedding": vector
            }
        })

    print("Indexing documents...")

    success, errors = bulk(
        es,
        actions,
        refresh=True,
        raise_on_error=False
    )

    print("Successfully indexed:", success)
    print("Indexing errors:", len(errors))


if __name__ == "__main__":
    index_documents()
