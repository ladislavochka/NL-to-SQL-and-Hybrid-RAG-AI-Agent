from app.rag.bm25_search import bm25_search
from app.rag.vector_search import vector_search


def hybrid_search(query, top_k=5):
    bm25_results = bm25_search(query, top_k=top_k)
    vector_results = vector_search(query, top_k=top_k)

    scores = {}
    documents = {}

    rank_constant = 60

    for results in [bm25_results, vector_results]:
        for rank, document in enumerate(results, start=1):
            key = (
                document["source"],
                document["chunk_id"]
            )

            if key not in scores:
                scores[key] = 0
                documents[key] = document

            scores[key] += 1 / (rank_constant + rank)

    ranked_keys = sorted(
        scores,
        key=lambda key: scores[key],
        reverse=True
    )

    final_results = []

    for key in ranked_keys[:top_k]:
        document = documents[key].copy()
        document["rrf_score"] = scores[key]
        final_results.append(document)

    return final_results


if __name__ == "__main__":
    results = hybrid_search("refund within 30 days")

    for result in results:
        print("\nSource:", result["source"])
        print("Chunk:", result["chunk_id"])
        print("RRF score:", result["rrf_score"])
        print("Content:", result["content"])
