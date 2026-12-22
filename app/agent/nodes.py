import json
import re

from langchain_ollama import ChatOllama

from app.agent.classifier import classify_query
from app.tools.sql_tool import run_sql_query
from app.rag.hybrid_search import hybrid_search


llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)


def classify_node(state):
    query_type = classify_query(state["question"])

    return {
        "query_type": query_type
    }


def generate_sql(question):
    prompt = f"""
You are a PostgreSQL expert.

Generate one SQL SELECT query for the user's question.

Database schema:

Table campaigns:
- id
- name
- channel
- budget

Table customers:
- id
- name
- email
- company

Table orders:
- id
- customer_id
- campaign_id
- total_amount
- order_date
- delivery_status

Rules:
- Generate only SELECT or WITH queries.
- Use only the tables and columns listed above.
- Use JOIN when necessary.
- Do not generate INSERT, UPDATE, DELETE or DROP.
- Return only SQL without explanations or Markdown.

Question:
{question}
"""

    response = llm.invoke(prompt)
    query = response.content.strip()

    query = re.sub(r"^```(?:sql)?\s*", "", query, flags=re.IGNORECASE)
    query = re.sub(r"\s*```$", "", query)

    return query.strip()


def execute_sql(question):
    query = generate_sql(question)

    if not query.lower().startswith(("select", "with")):
        raise ValueError("Generated query is not a SELECT query.")

    result = run_sql_query(query)

    return query, result


def sql_node(state):
    try:
        query, result = execute_sql(state["question"])

        return {
            "sql_query": query,
            "sql_result": result,
            "error": ""
        }

    except Exception as error:
        return {
            "error": str(error)
        }


def rag_node(state):
    try:
        documents = hybrid_search(
            state["question"],
            top_k=5
        )

        sources = [
            {
                "document": doc["source"],
                "chunk_id": doc["chunk_id"],
                "score": doc["rrf_score"]
            }
            for doc in documents
        ]

        return {
            "retrieved_documents": documents,
            "sources": sources,
            "error": ""
        }

    except Exception as error:
        return {
            "error": str(error)
        }


def hybrid_node(state):
    try:
        query, sql_result = execute_sql(state["question"])

        documents = hybrid_search(
            state["question"],
            top_k=5
        )

        sources = [
            {
                "document": doc["source"],
                "chunk_id": doc["chunk_id"],
                "score": doc["rrf_score"]
            }
            for doc in documents
        ]

        return {
            "sql_query": query,
            "sql_result": sql_result,
            "retrieved_documents": documents,
            "sources": sources,
            "error": ""
        }

    except Exception as error:
        return {
            "error": str(error)
        }


def generate_answer(state):
    if state["query_type"] == "UNKNOWN":
        return {
            "answer": (
                "I can only answer questions about "
                "company data and internal documents."
            )
        }

    sql_context = json.dumps(
        state.get("sql_result", []),
        indent=2,
        default=str
    )

    documents = state.get("retrieved_documents", [])

    rag_context = "\n\n".join(
        [
            f"Source: {doc['source']}\n"
            f"Content: {doc['content']}"
            for doc in documents
        ]
    )

    if not state.get("sql_result") and not documents:
        return {
            "answer": (
                "I could not find enough information "
                "to answer this question. "
                + state.get("error", "")
            )
        }

    prompt = f"""
You are a business intelligence assistant.

Answer the user's question using only the provided evidence.

Question:
{state['question']}

Query type:
{state['query_type']}

SQL results:
{sql_context}

Retrieved documents:
{rag_context}

Rules:
- Do not invent facts.
- Use only the provided SQL results and documents.
- If the evidence is insufficient, explain what is missing.
- Answer in the same language as the user's question.
- Be concise and clear.
"""

    response = llm.invoke(prompt)

    return {
        "answer": response.content.strip()
    }