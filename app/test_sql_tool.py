from app.tools.sql_tool import run_sql_query

query = """
SELECT
    id,
    name,
    channel,
    budget
FROM campaigns
"""

try:
    results = run_sql_query(query)

    print("SQL query executed successfully!")
    print("Results:")

    for row in results:
        print(row)

except Exception as error:
    print("Error:")
    print(error)