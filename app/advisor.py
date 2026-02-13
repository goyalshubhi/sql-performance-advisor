# ---------- RULE ENGINE ----------
def suggest_optimizations(plan_text, query):
    suggestions = []

    plan = plan_text.lower()
    q = query.lower()

    if "seq scan" in plan:
        suggestions.append("Sequential Scan → Consider adding an INDEX.")

    if "nested loop" in plan:
        suggestions.append("Nested Loop Join → Can be slow for large tables.")

    if "hash join" in plan:
        suggestions.append("Hash Join → Efficient for large joins.")

    if "sort" in plan:
        suggestions.append("Sorting detected → Add INDEX on ORDER BY column.")

    if "select *" in q:
        suggestions.append("Avoid SELECT * → Fetch only needed columns.")

    return suggestions


# ---------- QUERY REWRITE (SAFE + GENERIC) ----------
def suggest_query_rewrite(query):
    rewrites = []

    q_upper = query.upper().strip()

    # Only handle SELECT queries
    if not q_upper.startswith("SELECT"):
        return rewrites

    # Safe LIMIT suggestion
    if "LIMIT" not in q_upper:
        rewrites.append(query.strip() + " LIMIT 100")

    # Optional: comment suggestion for SELECT *
    if "SELECT *" in q_upper:
        rewrites.append("-- Suggestion: Replace * with explicit column names")

    return rewrites
