#!/usr/bin/env python3
"""Turn a Zotero CSV export into an Excel-friendly reading matrix."""

import argparse
import csv
import tempfile
from pathlib import Path


COLUMNS = [
    "Title", "Authors", "Year", "Journal", "DOI", "Abstract", "Tags",
    "Research question", "Key contribution", "Reading notes",
]


def pick(row, *names):
    return next((row.get(name, "").strip() for name in names if row.get(name)), "")


def year(value):
    for token in value.replace("/", "-").split("-"):
        if len(token) == 4 and token.isdigit():
            return token
    return value[:4] if value[:4].isdigit() else ""


def convert(source, destination):
    with open(source, encoding="utf-8-sig", newline="") as infile:
        rows = csv.DictReader(infile)
        with open(destination, "w", encoding="utf-8-sig", newline="") as outfile:
            writer = csv.DictWriter(outfile, fieldnames=COLUMNS)
            writer.writeheader()
            for row in rows:
                writer.writerow({
                    "Title": pick(row, "Title"),
                    "Authors": pick(row, "Author", "Authors"),
                    "Year": year(pick(row, "Publication Year", "Date")),
                    "Journal": pick(row, "Publication Title", "Journal"),
                    "DOI": pick(row, "DOI"),
                    "Abstract": pick(row, "Abstract Note", "Abstract"),
                    "Tags": pick(row, "Manual Tags", "Tags"),
                    "Research question": "",
                    "Key contribution": "",
                    "Reading notes": "",
                })


def demo():
    with tempfile.TemporaryDirectory() as folder:
        source = Path(folder) / "zotero.csv"
        output = Path(folder) / "matrix.csv"
        source.write_text(
            "Title,Author,Date,Publication Title,DOI\nA useful paper,Li Wei,2025-03-01,MOR,10.1/example\n",
            encoding="utf-8",
        )
        convert(source, output)
        with open(output, encoding="utf-8-sig", newline="") as file:
            row = next(csv.DictReader(file))
        assert row["Year"] == "2025" and row["Journal"] == "MOR"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", help="Zotero CSV export")
    parser.add_argument("output", nargs="?", help="Output CSV path")
    parser.add_argument("--demo", action="store_true", help="Run a self-check")
    args = parser.parse_args()
    if args.demo:
        demo()
        print("Self-check passed.")
    elif args.input and args.output:
        convert(args.input, args.output)
        print(f"Created {args.output}")
    else:
        parser.error("provide INPUT OUTPUT, or use --demo")
