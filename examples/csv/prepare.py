"""Create a fresh exercise with only the rules, exporter and sample data."""

import argparse
from pathlib import Path
import shutil


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="a new directory outside the repository")
    target = parser.parse_args().directory.resolve()
    here = Path(__file__).resolve().parent
    root = here.parents[1]
    if target == root or root in target.parents:
        parser.error("Choose a directory outside this repository.")
    if target.exists():
        parser.error("Directory already exists. Choose a new directory.")
    sources = [root / "AGENTS.md", here / "export.py", here / "input.csv"]
    if not all(source.is_file() for source in sources):
        parser.error("Missing exercise files. Run from an intact checkout.")
    target.mkdir()
    for source in sources:
        shutil.copyfile(source, target / source.name)
    print("Ready. Open the new exercise directory in Codex.")


if __name__ == "__main__":
    main()
