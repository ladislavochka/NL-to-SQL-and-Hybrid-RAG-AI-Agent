from langgraph.graph import StateGraph, END

from app.agent.state import AgentState
from app.agent.nodes import (
    classify_node,
    sql_node,
    rag_node,
    hybrid_node,
    generate_answer
)
from app.agent.router import route_query


workflow = StateGraph(AgentState)

workflow.add_node("classify", classify_node)
workflow.add_node("sql", sql_node)
workflow.add_node("rag", rag_node)
workflow.add_node("hybrid", hybrid_node)
workflow.add_node("generate_answer", generate_answer)

workflow.set_entry_point("classify")

workflow.add_conditional_edges(
    "classify",
    route_query,
    {
        "sql": "sql",
        "rag": "rag",
        "hybrid": "hybrid",
        "answer": "generate_answer"
    }
)

workflow.add_edge("sql", "generate_answer")
workflow.add_edge("rag", "generate_answer")
workflow.add_edge("hybrid", "generate_answer")

workflow.add_edge("generate_answer", END)

agent = workflow.compile()