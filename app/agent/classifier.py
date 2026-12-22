from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)

def classify_query(question: str) -> str:
    prompt = f"""
You are a query classifier for a business intelligence assistant.

Classify the user's question into exactly one category:

SQL:
Questions about structured business data:
revenue, sales, customers, orders, campaign budgets,
campaign performance and statistics.

RAG:
Questions about company documents:
policies, procedures, refund rules, instructions,
business strategies and internal knowledge.

HYBRID:
Questions that require both structured business data
and information from company documents.

UNKNOWN:
Questions unrelated to business data or company documents.

Return only one label:
SQL, RAG, HYBRID or UNKNOWN.

Question:
{question}
"""
    response = llm.invoke(prompt)
    result = response.content.strip().upper()

    for label in ["SQL", "RAG", "HYBRID", "UNKNOWN"]:
        if label in result:
            return label

    return "UNKNOWN"


if __name__ == "__main__":
    questions = [
        "What is the total revenue?",
        "How many days do customers have to request a refund?",
        "Which campaign generated the most revenue and what was its strategy?"
    ]

    for question in questions:
        print("\nQuestion:", question)
        print("Type:", classify_query(question))