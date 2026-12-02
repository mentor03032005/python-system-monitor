import json
import os
from datetime import datetime


def save_history(results):
    history_file = "history.json"

    if os.path.exists(history_file):
        with open(history_file, "r") as file:
            history = json.load(file)
    else:
        history = []

    history.append({
        "timestamp": datetime.now().isoformat(),
        "results": results
    })

    history = history[-50:]

    with open(history_file, "w") as file:
        json.dump(history, file, indent=4)