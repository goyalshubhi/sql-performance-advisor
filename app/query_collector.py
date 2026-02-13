from app.db import get_connection

def get_active_queries():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT query
        FROM pg_stat_statements
        WHERE query NOT ILIKE '%pg_stat%'
        LIMIT 5
    """)

    queries = [row[0] for row in cur.fetchall()]

    cur.close()
    conn.close()

    return queries
