import json
import os
from datetime import datetime


def log_event(session_id, event_type, product_id=None, metadata=None):
    log_entry = {
        "session_id": session_id,
        "event_type": event_type,
        "product_id": product_id,
        "timestamp": datetime.now().isoformat(),
        "metadata": metadata or {},
    }
    log_path = "data/analytics_log.json"
    os.makedirs(os.path.dirname(log_path), exist_ok=True)
    try:
        if os.path.exists(log_path):
            with open(log_path, "r") as f:
                data = json.load(f)
        else:
            data = []
        data.append(log_entry)
        with open(log_path, "w") as f:
            json.dump(data, f, indent=2)
    except Exception:
        pass
    return log_entry
