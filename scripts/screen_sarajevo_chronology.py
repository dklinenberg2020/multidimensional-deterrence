"""Screen the February 1994 UN Sarajevo chronology for timing language."""

import argparse
import csv
from pathlib import Path
import re

from lxml import html


TIMING = re.compile(
    r"\b(?:[01]?\d|2[0-3])[:.]\d{2}\b(?:\s*(?:[ap]\.?m\.?))?"
    r"|\b(?:[01]?\d|2[0-3])\s*[ap]\.?m\.?\b"
    r"|\b[0-2]\d[0-5]\d\s*(?:hours|hrs)\b"
    r"|\b(?:early morning|morning|afternoon|at noon|midnight|evening|at dawn|around dawn|overnight)\b",
    re.IGNORECASE,
)


def plain_text(fragment):
    tree = html.fragment_fromstring(fragment, create_parent=True)
    for note in tree.xpath(".//small"):
        note.drop_tree()
    return " ".join(tree.text_content().split())


def screen(source):
    document = source.read_text(encoding="latin-1")
    start = document.index("<H3><A NAME=II.W ")
    month = document[start:document.index("</BODY>", start)]
    days = re.split(r"<H4><A NAME=II\.W\.(\d+).*?</H4>", month, flags=re.DOTALL)
    if [int(day) for day in days[1::2]] != list(range(1, 29)):
        raise ValueError("Expected 28 February day headings")
    for day, body in zip(days[1::2], days[2::2]):
        parts = re.split(r"<A NAME=par(\d+)>", body, flags=re.IGNORECASE)
        for number, fragment in zip(parts[1::2], parts[2::2]):
            paragraph = re.split(r"<(?:H[345]|D[DT])\b", fragment, maxsplit=1, flags=re.IGNORECASE)[0]
            matches = TIMING.finditer(plain_text(paragraph))
            yield {
                "heading_date": f"1994-02-{int(day):02d}",
                "paragraph": number,
                "time_language_candidates": " | ".join(match.group() for match in matches),
                "source_anchor": f"II.W.{int(day)}",
            }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chronology_html", type=Path)
    parser.add_argument("output_csv", type=Path)
    args = parser.parse_args()
    rows = list(screen(args.chronology_html))
    if len({row["paragraph"] for row in rows}) != len(rows):
        raise ValueError("Duplicate numbered paragraphs")
    with args.output_csv.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"{len(rows)} numbered paragraphs, {sum(bool(r['time_language_candidates']) for r in rows)} timing candidates")
