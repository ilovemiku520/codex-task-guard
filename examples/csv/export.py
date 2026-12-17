"""CSV export exercise. Run with Python 3.9 or later."""

import csv
from pathlib import Path
import sys


def export(source, target, page_size=3):
    with source.open("r", encoding="utf-8", newline="") as stream:
        reader = csv.reader(stream)
        header = next(reader)
        rows = list(reader)

    with target.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(header)
        for start in range(0, len(rows) - 1, page_size):
            writer.writerows(rows[start : start + page_size])


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python export.py INPUT.csv OUTPUT.csv")
    export(Path(sys.argv[1]), Path(sys.argv[2]))
