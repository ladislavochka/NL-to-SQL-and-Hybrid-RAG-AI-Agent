
from app.agent.graph import agent


def ask_agent(question: str):
    initial_state = {
        "question": question,
        "query_type": "",
        "sql_query": "",
        "sql_result": [],
        "retrieved_documents": [],
        "sources": [],
        "answer": "",
        "error": ""
    }

    result = agent.invoke(initial_state)

    print("\nQUESTION:")
    print(question)

    print("\nQUERY TYPE:")
    print(result.get("query_type"))

    print("\nGENERATED SQL:")
    print(result.get("sql_query", ""))

    print("\nSQL RESULTS:")
    print(result.get("sql_result", []))

    print("\nSOURCES:")
    for source in result.get("sources", []):
        print(source)

    print("\nANSWER:")
    print(result.get("answer", ""))

    if result.get("error"):
        print("\nERROR:")
        print(result["error"])


if __name__ == "__main__":
    question = input("Ask your business question: ")
    ask_agent(question)
