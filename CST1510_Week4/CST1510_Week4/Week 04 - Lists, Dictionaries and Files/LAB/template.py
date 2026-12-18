"""
RECORD CHECK - IT lane
========================

Name  :
Lane  : IT
Date  :

Run it: python template.py
"""


def check_record(value, limit):
    """Return the difference, percentage and status for one record."""
    difference = value - limit
    percent = (value / limit) * 100
    status = "OVER LIMIT" if value > limit else "OK"
    return difference, percent, status


def print_report(label, difference, percent, status):
    """Print one formatted report line."""
    print(f"{label}: difference={difference:.1f}, percent={percent:.1f}%, status={status}")


def load_records(path):
    """Read label,value,limit lines and return a list of dictionaries."""
    records = []

    with open(path) as f:
        for line in f:
            label, value, limit = line.strip().split(",")
            records.append({
                "label": label,
                "value": float(value),
                "limit": float(limit),
            })

    return records


path = "project_records.txt"

try:
    records = load_records(path)
except FileNotFoundError:
    print_report("FILE ERROR", 0, 0, f"{path} not found; starting with no records")
    records = []

over_limit_count = 0

with open("results.txt", "w") as output:
    for record in records:
        difference, percent, status = check_record(
            record["value"], record["limit"]
        )
        print_report(record["label"], difference, percent, status)
        output.write(f"{record['label']},{status}\n")

        if status == "OVER LIMIT":
            over_limit_count += 1

print_report("SUMMARY", 0, 0, f"{over_limit_count} of {len(records)} were over limit")
