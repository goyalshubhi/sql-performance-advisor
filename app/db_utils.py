from app.db import get_connection

def get_columns(table_name):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    SELECT column_name
    FROM information_schema.columns
    WHERE table_name = %s
""", (table_name,))

    cols = [row[0] for row in cur.fetchall()]

    cur.close()
    conn.close()

    return cols
