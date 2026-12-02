#!/usr/bin/env python3
"""Screen the original headerless Afghan War Diary CSV without exporting narratives."""

import argparse
import csv
import json
import re
from collections import Counter
from datetime import datetime
from pathlib import Path

ACTION_TYPES = {"Enemy Action", "Friendly Action"}
ATTACK_CANDIDATE_CATEGORIES = {"attack", "ambush", "direct fire", "indirect fire"}
TRACKING_YEAR = re.compile(r"^(20\d{2})-\d{3}-")


def audit(source: Path) -> dict:
    report_keys = set()
    dates = Counter()
    types = Counter()
    groups = {}
    records = 0

    with source.open(encoding="utf-8", newline="") as source_file:
        for row in csv.reader(source_file):
            records += 1
            if len(row) != 32:
                raise ValueError(f"CSV record {records} has {len(row)} fields, expected 32")
            key, raw_date, action_type, category, tracking = row[:5]
            timestamp = datetime.fromisoformat(raw_date)
            report_keys.add(key)
            dates[timestamp.date().isoformat()] += 1
            types[action_type] += 1
            if action_type not in ACTION_TYPES:
                continue

            year = str(timestamp.year)
            group = groups.setdefault(action_type, {})
            counts = group.setdefault(year, Counter())
            counts["all_reports"] += 1
            category_candidate = category.strip().casefold() in ATTACK_CANDIDATE_CATEGORIES
            midnight_minute = timestamp.hour == 0 and timestamp.minute == 0
            counts["midnight_minute"] += midnight_minute
            counts["non_midnight_minute"] += not midnight_minute
            counts["narrow_category_reports"] += category_candidate
            counts["narrow_category_non_midnight_minute"] += category_candidate and not midnight_minute
            counts["any_positive_casualty_field"] += any(
                field.isdecimal() and int(field) > 0 for field in row[13:21]
            )
            tracking_match = TRACKING_YEAR.match(tracking)
            if tracking_match:
                counts["tracking_year_comparable"] += 1
                counts["tracking_year_differs"] += tracking_match[1] != year

    return {
        "records": records,
        "unique_report_keys": len(report_keys),
        "earliest_date": min(dates),
        "latest_date": max(dates),
        "dates_with_at_least_one_report": len(dates),
        "report_types": dict(types),
        "narrow_candidate_categories": sorted(ATTACK_CANDIDATE_CATEGORIES),
        "by_action_type_and_year": groups,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Unpacked, unmodified Afghan War Diary CSV")
    args = parser.parse_args()
    print(json.dumps(audit(args.source), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
