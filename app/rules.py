def detect_select_star(query):
    if "SELECT *" in query.upper():
        return "Avoid SELECT *. Fetch only required columns."
    return None


def detect_seq_scan(plan_text):
    if "Seq Scan" in plan_text:
        return "Sequential Scan detected. Table is being fully scanned."
    return None


def suggest_index_sql(query):
    if "WHERE" in query.upper():
        column = query.upper().split("WHERE")[1].split("=")[0].strip()
        return f"CREATE INDEX idx_{column.lower()} ON customers({column.lower()});"
    return None


def explain_plan_simple(plan_text):
    explanation = []

    if "Seq Scan" in plan_text:
        explanation.append("Database is scanning entire table because no index exists.")

    if "Index Scan" in plan_text:
        explanation.append("Database is using index for faster lookup.")

    if "Nested Loop" in plan_text:
        explanation.append("Nested loop join detected — can be slow on large tables.")

    if "Hash Join" in plan_text:
        explanation.append("Hash join detected — efficient for large joins.")

    return explanation

def complexity_score(query):
    score = 0
    q = query.upper()

    if "JOIN" in q:
        score += 20
    if "GROUP BY" in q:
        score += 15
    if "ORDER BY" in q:
        score += 10
    if "SELECT *" in q:
        score += 15
    if "WHERE" not in q:
        score += 25

    return min(score, 100)

def detect_join_issues(plan_text):
    warnings = []

    if "Nested Loop" in plan_text:
        warnings.append("Nested Loop Join detected — may be slow for large datasets.")

    if "Hash Join" in plan_text:
        warnings.append("Hash Join detected — efficient for large joins.")

    if "Merge Join" in plan_text:
        warnings.append("Merge Join detected — good for sorted data.")

    return warnings

def risk_category(score):
    if score < 30:
        return "LOW"
    elif score < 60:
        return "MEDIUM"
    else:
        return "HIGH"
    
def detect_unused_index(plan_text):
    if "Seq Scan" in plan_text:
        return "Existing indexes may not be used effectively."
    return None


