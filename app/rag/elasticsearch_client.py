import os

from dotenv import load_dotenv
from elasticsearch import Elasticsearch


load_dotenv()

ELASTICSEARCH_URL = os.getenv(
    "ELASTICSEARCH_URL",
    "http://localhost:9200"
)

INDEX_NAME = "company_documents"

es = Elasticsearch(ELASTICSEARCH_URL)


def create_index():
    if es.indices.exists(index=INDEX_NAME):
        print(f"Index '{INDEX_NAME}' already exists.")
        return

    mapping = {
        "properties": {
            "content": {
                "type": "text"
            },
            "source": {
                "type": "keyword"
            },
            "file_type": {
                "type": "keyword"
            },
            "chunk_id": {
                "type": "integer"
            },
            "embedding": {
                "type": "dense_vector",
                "dims": 768,
                "index": True,
                "similarity": "cosine"
            }
        }
    }

    es.indices.create(
        index=INDEX_NAME,
        mappings=mapping
    )

    print(f"Index '{INDEX_NAME}' created successfully!")


if __name__ == "__main__":
    print("Elasticsearch connected:", es.ping())
    create_index()
