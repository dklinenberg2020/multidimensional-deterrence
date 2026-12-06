"""Screen each sampled War Diary report for clock context without exporting text."""

import argparse
import csv
from pathlib import Path
import re

from sample_afghan_matched_windows import CLOCK


ACTION = re.compile(
    r"\b(?:impacted|exploded|detonated|opened fire|returned fire|received (?:enemy |incoming )?fire|"
    r"fired|engaged|observed an? (?:airburst|explosion)|stopped|detained|struck)\b", re.I
)
ADMIN = re.compile(
    r"\b(?:event title|update|clos(?:ed|ure)|requested|post(?:ed|ing)|report(?:ed|s|ing)?|"
    r"assess(?:ed|ment)|end of|ended|mission complete|received call)\b", re.I
)
CLOCK_LINE = re.compile(r"^\s*(?:at\s+)?(?:\*+\s*)?$", re.I)


def contexts(narrative):
    kinds = {"action_clock_cues": 0, "report_or_status_clock_cues": 0, "unresolved_clock_cues": 0}
    for line in narrative.splitlines():
        clocks = list(CLOCK.finditer(line))
        for i, clock in enumerate(clocks):
            previous = clocks[i - 1].end() if i else 0
            following = clocks[i + 1].start() if i + 1 < len(clocks) else len(line)
            before = line[previous:clock.start()]
            after = line[clock.end():following]
            first_clause = re.split(r"[.!?](?=\s|$)", after, maxsplit=1)[0][:140]
            action = ACTION.search(first_clause)
            admin = ADMIN.search(first_clause)
            if CLOCK_LINE.fullmatch(before) and action and (not admin or action.start() < admin.start()):
                key = "action_clock_cues"
            elif ADMIN.search(before[-35:]) or admin:
                key = "report_or_status_clock_cues"
            else:
                key = "unresolved_clock_cues"
            kinds[key] += 1
    return kinds


def audit(source, sample, review):
    with sample.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    by_number = {int(row["source_row"]): row for row in rows}
    if len(by_number) != len(rows):
        raise ValueError("Repeated source row in the matched-window sample")
    with review.open(newline="", encoding="utf-8") as stream:
        reviewed = {int(row["source_row"]): row["clock_interpretation"] for row in csv.DictReader(stream)}
    if not reviewed.keys() <= by_number.keys():
        raise ValueError("Context review contains a row outside the matched-window sample")
    results = {}
    with source.open(newline="", encoding="utf-8") as stream:
        for number, raw in enumerate(csv.reader(stream), 1):
            row = by_number.get(number)
            if row is None:
                continue
            if raw[:4] != [row[k] for k in ("report_key", "reported_timestamp", "report_type", "category")]:
                raise ValueError(f"Sample and raw input differ on source row {number}")
            counts = contexts(raw[6])
            if sum(counts.values()) != int(row["narrative_clock_candidates"]):
                raise ValueError(f"Clock expression count changed on source row {number}")
            results[number] = {
                "source_row": number, "province": row["province"], "report_type": row["report_type"],
                "category_group": row["category_group"], **counts,
                "manual_clock_interpretation": reviewed.get(number, ""),
            }
    return [results[int(row["source_row"])] for row in rows]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("sample", type=Path)
    parser.add_argument("review", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    rows = audit(args.source, args.sample, args.review)
    with args.output.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
