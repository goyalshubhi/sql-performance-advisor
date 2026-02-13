def extract_plan_features(plan_text):
    features = {
        "seq_scan": 0,
        "index_scan": 0,
        "nested_loop": 0,
        "hash_join": 0,
        "merge_join": 0,
        "total_cost": 0,
        "rows": 0
    }

    for line in plan_text.split("\n"):
        line = line.lower()

        if "seq scan" in line:
            features["seq_scan"] += 1
        if "index scan" in line:
            features["index_scan"] += 1
        if "nested loop" in line:
            features["nested_loop"] += 1
        if "hash join" in line:
            features["hash_join"] += 1
        if "merge join" in line:
            features["merge_join"] += 1

        if "cost=" in line:
            try:
                cost_part = line.split("cost=")[1].split(" ")[0]
                features["total_cost"] += float(cost_part.split("..")[1])
            except:
                pass

        if "rows=" in line:
            try:
                features["rows"] += int(line.split("rows=")[1].split(" ")[0])
            except:
                pass

    return features
