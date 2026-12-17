"""Check an exercise directory's export.py using only its command-line interface."""

import argparse
import csv
from pathlib import Path
import subprocess
import sys
import tempfile


def cases():
    yield "header-only", []
    for count in range(1, 8):
        for label, separator in (("plain", " "), ("comma", ",")):
            yield f"{label}/{count}", [f"item{separator}{i}" for i in range(count)]
    yield "special/6", ["茶", 'say "hi"', "two\nlines", "", "café", 'a,"b"']


def check(script, names):
    expected = [["id", "name"]] + [[str(i), name] for i, name in enumerate(names, 1)]
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "source.csv"
        result = Path(tmp) / "result.csv"
        with source.open("w", encoding="utf-8", newline="") as stream:
            csv.writer(stream).writerows(expected)

        run = subprocess.run(
            [sys.executable, script, source, result],
            cwd=tmp,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=5,
        )
        if run.returncode:
            return f"export exited with code {run.returncode}"
        if not result.is_file():
            return "missing result.csv"
        with result.open(encoding="utf-8", newline="") as stream:
            actual = list(csv.reader(stream, strict=True))

    if actual[:1] != expected[:1]:
        return "missing or changed header"
    if len(actual) != len(expected):
        return f"expected {len(names)} data rows, got {len(actual) - 1}"
    for i, (want, got) in enumerate(zip(expected[1:], actual[1:]), 1):
        if want != got:
            return f"data row {i} differs"
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="directory containing export.py")
    script = parser.parse_args().directory.resolve() / "export.py"
    if not script.is_file():
        print("FAIL: exercise directory must contain export.py")
        return 1

    tests = list(cases())
    failures = 0
    for label, names in tests:
        try:
            error = check(script, names)
        except (OSError, UnicodeError, csv.Error, subprocess.TimeoutExpired) as exc:
            error = type(exc).__name__
        if error:
            print(f"FAIL {label}: {error}")
            failures += 1
    print(f"{len(tests) - failures}/{len(tests)} passed")
    return int(failures > 0)


if __name__ == "__main__":
    sys.exit(main())
