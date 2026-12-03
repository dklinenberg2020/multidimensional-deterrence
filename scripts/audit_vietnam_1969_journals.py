"""Audit the 1969 journal inventory, selected observations and VNDBA coverage."""

import argparse
import csv
from collections import Counter
from hashlib import file_digest
import json
from math import hypot
from pathlib import Path
import re
from subprocess import check_output


def read_rows(path):
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def inventory(directory):
    for url in (directory / "urls.txt").read_text().splitlines():
        path = directory / url.rsplit("/", 1)[-1]
        info = check_output(["pdfinfo", str(path)], text=True)
        with path.open("rb") as stream:
            digest = file_digest(stream, "sha256").hexdigest()
        if path.stem.startswith("S_"):
            kind = "monthly_summary"
        elif re.fullmatch(r"69-\d{2}-\d{1,2}-\d{1,2}", path.stem):
            kind = "daily_journal_part"
        else:
            kind = "separate_attachment"
        pages = int(re.search(r"^Pages:\s+(\d+)", info, re.MULTILINE)[1])
        extracted = check_output(["pdftotext", str(path), "-"], text=True).split("\f")[:pages]
        yield {
            "file": path.name,
            "kind": kind,
            "pages": pages,
            "pages_with_at_least_35_letter_tokens": sum(
                len(re.findall(r"[A-Za-z]{3,}", page)) >= 35 for page in extracted
            ),
            "bytes": path.stat().st_size,
            "sha256": digest,
            "source_url": url,
        }


def pair_audit(pair_path, attack_path):
    attacks = [
        row for row in read_rows(attack_path)
        if row["start_date_as_reported"].startswith("1969-")
    ]
    ground = {
        row["source_master_event_id"]: row["initiating_side"]
        for row in attacks if row["source_series"] == "VNDBA"
    }
    comparisons = []
    pairs = [row for row in read_rows(pair_path) if row["year"] == "1969"]
    for radius, minutes in [(5, 60), (5, 30), (1, 60)]:
        selected = [
            row for row in pairs
            if float(row["distance_km"]) <= radius and float(row["gap_minutes"]) <= minutes
        ]
        comparisons.append({
            "radius_km": radius,
            "maximum_gap_minutes": minutes,
            "pairs": len(selected),
            "distinct_dates": len({row["date"] for row in selected}),
            "distinct_provinces": len({row["province"] for row in selected}),
            "earlier_side_counts": Counter(row["earlier_side"] for row in selected),
            "earlier_positive_human": sum(row["earlier_human_positive"] == "True" for row in selected),
            "earlier_positive_material": sum(row["earlier_material_positive"] == "True" for row in selected),
            "earlier_positive_human_and_material": sum(
                row["earlier_human_positive"] == row["earlier_material_positive"] == "True"
                for row in selected
            ),
            "earlier_positive_duration_ends_before_later_start": sum(
                row["recorded_positive_earlier_duration_ends_before_later_start"] == "True"
                for row in selected
            ),
            "both_endpoints_in_incident_attack_file": sum(
                row["earlier_id"] in ground and row["later_id"] in ground for row in selected
            ),
        })
    source_counts = Counter((row["source_series"], row["initiating_side"]) for row in attacks)
    return {
        "baseline_pairs": len(pairs),
        "incident_attacks_by_source_and_side": [
            {"series": series, "side": side, "attacks": count}
            for (series, side), count in sorted(source_counts.items())
        ],
        "comparisons": comparisons,
    }


def grid_audit(native_path):
    """Compare native starts near the Jan 21 D Company reference position."""
    day = "1969-01-21"
    nearby = []
    with native_path.open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            grid = re.fullmatch(r"YA(\d{3})(\d{3})", row["utm_coordinates"].strip().upper())
            if not grid or not row["start_date"]:
                continue
            same_day = row["start_date"] == day
            spans_day = row["start_date"] < day <= row["completion_date"]
            if not (same_day or spans_day):
                continue
            distance = hypot(int(grid[1]) - 937, int(grid[2]) - 683) / 10
            if distance <= 10:
                nearby.append({
                    "source_row_id": row["source_row_id"],
                    "sitrep_number": row["sitrep_number"],
                    "grid": grid[0],
                    "distance_km": round(distance, 3),
                    "start_date": row["start_date"],
                    "start_time": row["start_time"],
                    "completion_date": row["completion_date"],
                    "completion_time": row["completion_time"],
                    "initiating_side": row["initiating_side"],
                })
    return sorted(nearby, key=lambda row: (row["start_date"], row["start_time"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("journals", type=Path)
    parser.add_argument("pairs", type=Path)
    parser.add_argument("attacks", type=Path)
    parser.add_argument("native", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()

    sources = list(inventory(args.journals))
    pages_by_source = {row["file"]: row["pages"] for row in sources}
    observations = read_rows(args.output / "journal-observations.csv")
    observation_ids = {row["observation_id"] for row in observations}
    if len(observation_ids) != len(observations) or any(
        None in row or not 1 <= int(row["pdf_page"]) <= pages_by_source[row["source_pdf"]]
        or (row["related_observation_id"] and row["related_observation_id"] not in observation_ids)
        for row in observations
    ):
        raise ValueError("Duplicate ID or invalid source page or observation reference")
    with (args.output / "source-register.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(sources[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(sources)
    result = {
        "pdfs": len(sources),
        "pages": sum(pages_by_source.values()),
        "pdfs_by_kind": Counter(row["kind"] for row in sources),
        "daily_journal_pages": sum(row["pages"] for row in sources if row["kind"] == "daily_journal_part"),
        "daily_journal_pages_with_at_least_35_letter_tokens": sum(
            row["pages_with_at_least_35_letter_tokens"]
            for row in sources if row["kind"] == "daily_journal_part"
        ),
        "reviewed_observations": len(observations),
        "native_vndba_rows_within_10_km_of_YA937683_on_or_spanning_1969_01_21": grid_audit(args.native),
        **pair_audit(args.pairs, args.attacks),
    }
    (args.output / "audit.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
