from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.agent.graph import agent
from app.rag.indexing import index_documents
from app.rag.elasticsearch_client import es, INDEX_NAME


router = APIRouter()


class AskRequest(BaseModel):
    question: str = Field(
        min_length=3,
        max_length=2000,
        description="Question for the AI agent"
    )


class AskResponse(BaseModel):
    question: str
    query_type: str
    answer: str
    sql_query: str = ""
    sql_result: list[dict] = []
    sources: list[dict] = []


@router.get("/health")
def health_check():
    try:
        elasticsearch_status = es.ping()

        return {
            "status": "ok",
            "agent": "available",
            "elasticsearch": elasticsearch_status
        }

    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail=f"Service unavailable: {error}"
        )


@router.post("/ask", response_model=AskResponse)
def ask_question(request: AskRequest):
    initial_state = {
        "question": request.question,
        "query_type": "",
        "sql_query": "",
        "sql_result": [],
        "retrieved_documents": [],
        "sources": [],
        "answer": "",
        "error": ""
    }

    try:
        result = agent.invoke(initial_state)

        if result.get("error") and not result.get("answer"):
            raise HTTPException(
                status_code=500,
                detail=result["error"]
            )

        return {
            "question": request.question,
            "query_type": result.get("query_type", "UNKNOWN"),
            "answer": result.get("answer", ""),
            "sql_query": result.get("sql_query", ""),
            "sql_result": result.get("sql_result", []),
            "sources": result.get("sources", [])
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Agent execution failed: {error}"
        )


@router.get("/documents")
def get_documents():
    try:
        response = es.search(
            index=INDEX_NAME,
            query={"match_all": {}},
            size=100,
            source_includes=["content", "source", "file_type", "chunk_id"]
        )

        documents = []

        for hit in response["hits"]["hits"]:
            documents.append({
                "id": hit["_id"],
                **hit["_source"]
            })

        return {
            "total": response["hits"]["total"]["value"],
            "documents": documents
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Could not retrieve documents: {error}"
        )


@router.post("/documents/reindex")
def reindex_documents():
    try:
        index_documents()

        return {
            "status": "success",
            "message": "Document indexing process completed."
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Document indexing failed: {error}"
        )
