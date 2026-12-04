import csv
from pathlib import Path



def read_users_csv(file_path: str = "data/users.csv") -> list[tuple[str, str,str]]:
    rows = []
    path = Path(file_path)
    with path.open(mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append((row["username"].strip(),row["password"].strip(),row["expected_result"].strip(),))
    return rows