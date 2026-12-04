import csv
from pathlib import Path


def read_login_data(file_path="data/users.csv"):
    rows = []
    with Path(file_path).open(mode='r', encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append((row["username"], row["password"], row["expected"]))
        return rows

