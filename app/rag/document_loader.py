from pathlib import Path

from langchain_core.documents import Document
from pypdf import PdfReader
from docx import Document as DocxDocument


DOCUMENTS_DIR = Path("data/documents")


def load_documents():
    documents = []

    for file_path in DOCUMENTS_DIR.iterdir():
        if not file_path.is_file():
            continue

        suffix = file_path.suffix.lower()

        if suffix in [".txt", ".md"]:
            content = file_path.read_text(encoding="utf-8")

        elif suffix == ".pdf":
            reader = PdfReader(file_path)
            content = "\n".join(
                page.extract_text() or ""
                for page in reader.pages
            )

        elif suffix == ".docx":
            doc = DocxDocument(file_path)
            content = "\n".join(
                paragraph.text
                for paragraph in doc.paragraphs
            )

        else:
            continue

        if not content.strip():
            continue

        documents.append(
            Document(
                page_content=content,
                metadata={
                    "source": file_path.name,
                    "file_type": suffix.replace(".", "")
                }
            )
        )

    return documents


if __name__ == "__main__":
    loaded_documents = load_documents()

    print("Documents loaded:", len(loaded_documents))

    for document in loaded_documents:
        print(document.metadata["source"])
