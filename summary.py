
import json
import os


def show_summary():
    history_file = "history.json"

    if not os.path.exists(history_file):
        print("No monitoring history found.")
        return

    with open(history_file, "r") as file:
        history = json.load(file)

    totals = {}

    for run in history:
        for result in run["results"]:
            name = result["name"]
            status = result["status"]

            if name not in totals:
                totals[name] = {
                    "OK": 0,
                    "WARN": 0,
                    "FAIL": 0
                }

            totals[name][status] += 1

    print("\nMONITORING SUMMARY")
    print("==================")

    for name, counts in totals.items():
        print(f"\n{name}")
        print(f"OK: {counts['OK']}")
        print(f"WARN: {counts['WARN']}")
        print(f"FAIL: {counts['FAIL']}")
