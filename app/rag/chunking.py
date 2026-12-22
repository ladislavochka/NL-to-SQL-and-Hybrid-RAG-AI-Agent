from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.rag.document_loader import load_documents


def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = splitter.split_documents(documents)

    for index, chunk in enumerate(chunks):
        chunk.metadata["chunk_id"] = index

    return chunks


if __name__ == "__main__":
    documents = load_documents()
    chunks = split_documents(documents)

    print("Documents:", len(documents))
    print("Chunks:", len(chunks))

    for chunk in chunks[:3]:
        print("\nSource:", chunk.metadata["source"])
        print("Chunk ID:", chunk.metadata["chunk_id"])
        print("Content:", chunk.page_content[:200])
