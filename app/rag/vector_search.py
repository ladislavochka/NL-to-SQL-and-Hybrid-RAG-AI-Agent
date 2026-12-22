from app.rag.elasticsearch_client import es, INDEX_NAME
from app.rag.embeddings import create_query_embedding


def vector_search(query, top_k=5):
    query_vector = create_query_embedding(query)

    response = es.search(
        index=INDEX_NAME,
        knn={
            "field": "embedding",
            "query_vector": query_vector,
            "k": top_k,
            "num_candidates": 100
        },
        size=top_k
    )

    results = []

    for hit in response["hits"]["hits"]:
        results.append({
            "content": hit["_source"]["content"],
            "source": hit["_source"]["source"],
            "chunk_id": hit["_source"]["chunk_id"],
            "score": hit["_score"]
        })

    return results


if __name__ == "__main__":
    results = vector_search(
        "Can I get my money back after buying a service?"
    )

    for result in results:
        print("\nSource:", result["source"])
        print("Score:", result["score"])
        print("Content:", result["content"])
