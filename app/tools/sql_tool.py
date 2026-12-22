from sqlalchemy import text
from app.database.connection import engine


def run_sql_query(query: str, max_rows: int = 100):
    query = query.strip()

    if not query:
        raise ValueError("SQL query cannot be empty.")

    if not query.lower().startswith(("select", "with")):
        raise ValueError("Only SELECT queries are allowed.")

    if len(query) > 10000:
        raise ValueError("SQL query is too long.")

    if max_rows < 1 or max_rows > 1000:
        raise ValueError("max_rows must be between 1 and 1000.")

    try:
        with engine.begin() as connection:
            connection.execute(text("SET TRANSACTION READ ONLY"))
            connection.execute(text("SET LOCAL statement_timeout = '10s'"))

            result = connection.execute(text(query))
            rows = result.mappings().fetchmany(max_rows)

            return [dict(row) for row in rows]

    except Exception as error:
        raise RuntimeError(f"SQL execution failed: {error}") from error