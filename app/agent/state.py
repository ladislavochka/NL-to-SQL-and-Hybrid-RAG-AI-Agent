from typing import TypedDict, Any

class AgentState(TypedDict):
    question: str
    query_type: str
    sql_query: str
    sql_result: list[dict[str, Any]]
    retrieved_documents: list[dict[str, Any]]
    sources: list[dict[str, Any]]
    answer: str
    error: str