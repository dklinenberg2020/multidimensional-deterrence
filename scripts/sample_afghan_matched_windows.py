"""Draw a reproducible report sample for the Afghan War Diary timing audit."""

import argparse
from collections import Counter, defaultdict
import csv
from datetime import date, datetime
from hashlib import file_digest
import json
from pathlib import Path
import random
import re

from audit_afghan_war_diary import ACTION_TYPES, ATTACK_CANDIDATE_CATEGORIES


WINDOW_START = date(2009, 7, 1)
WINDOW_END = date(2009, 9, 30)
PROVINCES = ("Helmand", "Kunar")
SEED = 12062026
PER_STRATUM = 25
# Colon clocks, timeline prefixes and compact date-time groups. Candidates
# need review in context, including checks for report and closure times.
CLOCK = re.compile(
    r"(?<![\d:])(?:[01]\d|2[0-3]):[0-5]\d(?![\d:])"
    r"|(?<![\d:])(?:[01]\d|2[0-3])[0-5]\d\s*:"
    r"|(?<![\w:])(?:(?:0[1-9]|[12]\d|3[01])\s*)?(?:[01]\d|2[0-3])[0-5]\d"
    r"\s*(?:[ZDL](?=\W|$|[A-Z]{3,}\d)|HRS?\b|HOURS\b)"
    r"|(?<!\w)(?:0[1-9]|[12]\d|3[01])(?:[01]\d|2[0-3])[0-5]\d"
    r"(?:JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT|NOV|DEC)\d{2,4}\b",
    re.IGNORECASE,
)


def in_ring(x, y, ring):
    inside = False
    last_x, last_y = ring[-1][:2]
    for vertex in ring:
        next_x, next_y = vertex[:2]
        if (last_y > y) != (next_y > y):
            crossing = (next_x - last_x) * (y - last_y) / (next_y - last_y) + last_x
            if x < crossing:
                inside = not inside
        last_x, last_y = next_x, next_y
    return inside


def boundaries(path):
    features = json.loads(path.read_text())["features"]
    regions = {}
    for feature in features:
        name = feature["properties"]["shapeName"]
        if name not in PROVINCES:
            continue
        geometry = feature["geometry"]
        if geometry["type"] != "Polygon":
            raise ValueError(f"Expected a polygon for {name}")
        rings = geometry["coordinates"]
        x, y = zip(*(p[:2] for p in rings[0]))
        regions[name] = (min(x), max(x), min(y), max(y), rings)
    if set(regions) != set(PROVINCES):
        raise ValueError("Expected province polygons are missing")
    return regions


def province_at(lon, lat, regions):
    for province, (west, east, south, north, rings) in regions.items():
        if west <= lon <= east and south <= lat <= north:
            if in_ring(lon, lat, rings[0]) and not any(in_ring(lon, lat, ring) for ring in rings[1:]):
                return province
    return None


def collect(source, regions):
    strata = defaultdict(list)
    invalid = 0
    date_counts = defaultdict(set)
    with source.open(newline="", encoding="utf-8") as stream:
        for row_number, row in enumerate(csv.reader(stream), 1):
            if len(row) != 32:
                raise ValueError(f"Source data row {row_number} has {len(row)} fields")
            key, stamp, side, category = row[:4]
            if side not in ACTION_TYPES:
                continue
            timestamp = datetime.fromisoformat(stamp)
            if not WINDOW_START <= timestamp.date() <= WINDOW_END:
                continue
            try:
                lon, lat = float(row[24]), float(row[23])
            except ValueError:
                invalid += 1
                continue
            if not (60 <= lon <= 75 and 29 <= lat <= 39):
                invalid += 1
                continue
            province = province_at(lon, lat, regions)
            if province is None:
                continue
            date_counts[(province, side)].add(timestamp.date())
            group = "narrow attack" if category.strip().casefold() in ATTACK_CANDIDATE_CATEGORIES else "other"
            strata[(province, side, group)].append({
                "province": province,
                "report_type": side,
                "category_group": group,
                "source_row": row_number,
                "report_key": key,
                "reported_timestamp": stamp,
                "category": category,
                "midnight_minute": timestamp.hour == 0 and timestamp.minute == 0,
                "positive_structured_casualty": any(value.isdecimal() and int(value) > 0 for value in row[13:21]),
                "narrative_clock_candidates": len(CLOCK.findall(row[6])),
            })
    return strata, invalid, date_counts


def digest(path):
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("boundaries", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()

    strata, invalid, days = collect(args.source, boundaries(args.boundaries))
    generator = random.Random(SEED)
    sample = []
    summary = []
    for province in PROVINCES:
        for side in sorted(ACTION_TYPES):
            narrow = min(PER_STRATUM, len(strata[(province, side, "narrow attack")]))
            allocation = {"narrow attack": narrow, "other": 2 * PER_STRATUM - narrow}
            for category in ("narrow attack", "other"):
                records = strata[(province, side, category)]
                draws = allocation[category]
                if len(records) < draws:
                    raise ValueError(f"Stratum {(province, side, category)} has only {len(records)} reports")
                selected = generator.sample(records, draws)
                sample.extend(selected)
                summary.append({
                    "province": province,
                    "report_type": side,
                    "category_group": category,
                    "reports_in_window": len(records),
                    "source_report_days_any_category": len(days[(province, side)]),
                    "sampled": len(selected),
                    "sample_non_midnight_minutes": sum(not row["midnight_minute"] for row in selected),
                    "sample_with_clock_candidates": sum(row["narrative_clock_candidates"] > 0 for row in selected),
                    "sample_with_two_or_more_clock_candidates": sum(row["narrative_clock_candidates"] >= 2 for row in selected),
                    "sample_with_positive_structured_casualty": sum(row["positive_structured_casualty"] for row in selected),
                })

    if len({row["report_key"] for row in sample}) != len(sample):
        raise ValueError("Repeated report keys in the sample")
    args.output.mkdir(parents=True, exist_ok=True)
    with (args.output / "matched-window-sample.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(sample[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(sample)
    audit = {
        "window_start": WINDOW_START.isoformat(),
        "window_end": WINDOW_END.isoformat(),
        "province_geometry": "geoBoundaries gbOpen Afghanistan ADM1, represented boundary year 2007",
        "source_sha256": digest(args.source),
        "boundary_sha256": digest(args.boundaries),
        "sample_seed": SEED,
        "reports_sampled": len(sample),
        "source_action_reports_with_invalid_coordinate_during_window_all_regions": invalid,
        "strata": summary,
    }
    (args.output / "matched-window-audit.json").write_text(json.dumps(audit, indent=2) + "\n")


if __name__ == "__main__":
    main()
