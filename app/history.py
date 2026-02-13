import json
import os

FILE = "query_history.json"

def save_query(query, time):
    data = []

    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            data = json.load(f)

    data.append({"query": query, "time": time})

    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)


def get_slowest_queries():
    if not os.path.exists(FILE):
        return []

    with open(FILE, "r") as f:
        data = json.load(f)

    return sorted(data, key=lambda x: x["time"], reverse=True)[:3]

def save_training_sample(features, exec_time):
    record = {
        "features": features,
        "execution_time": exec_time
    }

    data = []
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            data = json.load(f)

    data.append(record)

    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)
