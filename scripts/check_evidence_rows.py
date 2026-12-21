from pathlib import Path
import csv
root = Path(__file__).resolve().parents[1] / "data"
def rows(n):
    f = next(root.glob(f"Data_S{n}_*.csv"))
    with f.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))
for n, expected in [(1,494),(3,95),(4,8),(5,2),(6,42),(7,10),(8,494),(13,12)]:
    actual = len(rows(n))
    assert actual == expected, (n, actual, expected)
    print(f"Data S{n}: {actual} rows")
assert sum(r["verification_tier"] == "verified_shift_interval" for r in rows(13)) == 2
print("PASS: source-verified held-out-group interval coverage cases = 2")
