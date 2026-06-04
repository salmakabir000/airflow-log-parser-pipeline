import json

def ingest_task():
    file_path = "data/raw.json"

    with open(file_path, "r") as f:
        data = json.load(f)

    with open("data/raw_copy.json", "w") as f:
        json.dump(data, f)

    print(f"Ingested {len(data)} records")
