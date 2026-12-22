from app.agent.state import AgentState


def route_after_generation(state: AgentState):
    if state.get("error"):
        return "end"

    if not state.get("sql_query"):
        return "end"

    return "execute"
def route_query(state):
    query_type = state.get("query_type", "UNKNOWN")

    if query_type == "SQL":
        return "sql"

    if query_type == "RAG":
        return "rag"

    if query_type == "HYBRID":
        return "hybrid"

    return "answer"