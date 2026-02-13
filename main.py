import time

from app.query_collector import get_active_queries
from app.explain import get_explain_plan, extract_execution_time, benchmark_query
from app.advisor import suggest_optimizations, suggest_query_rewrite
from app.history import save_query

print("SQL Performance Advisor Started...\n")

seen_queries = set()   # memory to avoid duplicates

while True:
    try:
        queries = get_active_queries()

        if not queries:
            print("No queries found...")
            time.sleep(5)
            continue

        for query in queries:

            # Skip duplicates
            if query in seen_queries:
                continue
            seen_queries.add(query)

            # Safety check – only SELECT
            if not query.strip().upper().startswith("SELECT"):
                continue

            print("\n==============================")
            print("NEW QUERY DETECTED:")
            print(query)
            print("==============================")

            # -------- EXPLAIN PLAN --------
            try:
                plan = get_explain_plan(query)
                exec_time = extract_execution_time(plan)
            except Exception as e:
                print("Failed to analyze query:", e)
                continue

            print("\n--- EXECUTION PLAN ---")
            print(plan)
            print(f"\nExecution Time: {exec_time} ms")

            # -------- RISK LEVEL --------
            if exec_time > 1000:
                risk = "HIGH"
            elif exec_time > 200:
                risk = "MEDIUM"
            else:
                risk = "LOW"

            print("Risk Level:", risk)

            # -------- SUGGESTIONS --------
            print("\n--- OPTIMIZATION SUGGESTIONS ---")
            suggestions = suggest_optimizations(plan, query)

            if not suggestions:
                print("No major issues detected.")
            else:
                for s in suggestions:
                    print("•", s)

            # -------- QUERY REWRITE --------
            rewrites = suggest_query_rewrite(query)

            if rewrites:
                print("\n--- SUGGESTED OPTIMIZED QUERIES ---")
                for idx, r in enumerate(rewrites, start=1):
                    print(f"\nOption {idx}:\n{r}")

                choice = input("\nExecute which option? (number / n to skip): ")

                if choice.isdigit():
                    opt_index = int(choice) - 1
                    if 0 <= opt_index < len(rewrites):
                        selected_query = rewrites[opt_index]
                        try:
                            new_time = benchmark_query(selected_query)
                            improvement = (
                                ((exec_time - new_time) / exec_time) * 100
                                if exec_time > 0 else 0
                            )

                            print("\nNew Execution Time:", new_time)
                            print("Performance Improvement:", round(improvement, 2), "%")
                        except Exception as e:
                            print("Benchmark failed:", e)
                else:
                    print("Skipped optimized execution.")

            # -------- SAVE HISTORY --------
            save_query(query, exec_time)

        # Wait before scanning again
        time.sleep(5)

    except KeyboardInterrupt:
        print("\nStopping advisor...")
        break

    except Exception as e:
        print("Unexpected error:", e)
        time.sleep(5)
