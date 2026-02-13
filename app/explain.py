import re
from app.db import get_connection


def sanitize_query(query):
    # Replace $1, $2 placeholders safely
    return re.sub(r"\$\d+", "1", query)


def get_explain_plan(query):
    conn = get_connection()
    cur = conn.cursor()

    clean_query = sanitize_query(query)

    cur.execute(f"EXPLAIN ANALYZE {clean_query}")
    plan_rows = cur.fetchall()

    cur.close()
    conn.close()

    return "\n".join(row[0] for row in plan_rows)


def extract_execution_time(plan_text):
    # find "Execution Time: 3.596 ms"
    match = re.search(r"Execution Time:\s+([\d.]+)\s+ms", plan_text)
    if match:
        return float(match.group(1))
    return 0.0


def benchmark_query(query):
    plan = get_explain_plan(query)
    return extract_execution_time(plan)
