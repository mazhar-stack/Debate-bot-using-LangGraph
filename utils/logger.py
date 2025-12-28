import json
from datetime import datetime
import os


def log_event(log_path, event_type, payload):
    os.makedirs(os.path.dirname(log_path), exist_ok=True)

    record = {
        "timestamp": datetime.utcnow().isoformat(),
        "type": event_type,
        **payload
    }

    with open(log_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")
