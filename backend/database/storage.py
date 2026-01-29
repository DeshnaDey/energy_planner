# backend/database/storage.py

import json
from pathlib import Path
from datetime import datetime

DATA_PATH = Path(__file__).parent / "sample_output.json"


def load_data():
    """
    Loads stored planning outputs.
    """
    if not DATA_PATH.exists():
        return []
    with open(DATA_PATH, "r") as f:
        return json.load(f)


def save_record(record):
    """
    Appends a new planning record.
    """
    data = load_data()
    record["timestamp"] = datetime.utcnow().isoformat()
    data.append(record)

    with open(DATA_PATH, "w") as f:
        json.dump(data, f, indent=2)
