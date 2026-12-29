"""Check duplicate CSV headers locally without reading records into a dict."""
import argparse
import csv
import json
import sys
from collections import defaultdict


def check(stream, trim=False):
    header = next(csv.reader(stream, strict=True), None)
    if not header:
        raise ValueError("Empty file or blank header row")
    groups = defaultdict(list)
    for column, name in enumerate(header, 1):
        groups[name.strip() if trim else name].append(column)
    return {key: cols for key, cols in groups.items() if len(cols) > 1}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="UTF-8 CSV, with or without BOM")
    parser.add_argument("--trim", action="store_true", help="Compare names after stripping outer whitespace")
    args = parser.parse_args()
    try:
        with open(args.csv_file, encoding="utf-8-sig", newline="") as stream:
            duplicates = check(stream, args.trim)
    except (ValueError, csv.Error, OSError) as error:
        print(json.dumps({"error": str(error)}), file=sys.stderr)
        return 2
    print(json.dumps({"duplicates": duplicates}, ensure_ascii=False))
    return int(bool(duplicates))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
