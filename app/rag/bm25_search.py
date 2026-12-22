from app.rag.elasticsearch_client import es, INDEX_NAME


def bm25_search(query, top_k=5):
    response = es.search(
        index=INDEX_NAME,
        query={
            "match": {
                "content": query
            }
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
    results = bm25_search("refund within 30 days")

    for result in results:
        print("\nSource:", result["source"])
        print("Score:", result["score"])
        print("Content:", result["content"])
