"""Count attack inputs and screen two-hour cross-area links in the current pilots."""

import argparse
import csv
from collections import Counter
from datetime import datetime
from itertools import pairwise
import json
from pathlib import Path


def csv_rows(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def ordnance_profile(row):
    # Keep the full set of expended type/caliber combinations, including mixed missions.
    return frozenset(
        (item["ordnance_type_code"], item["ordnance_caliber_expended"])
        for item in json.loads(row["conga_ordnance_details"])
        if item["ordnance_quantity_expended"] > 0
    )


def vietnam(path):
    attacks = csv_rows(path)
    counts = Counter(
        (row["start_date_as_reported"][:4], row["source_series"]) for row in attacks
    )
    ground = [row for row in attacks if row["source_series"] == "VNDBA"
              and row["start_date_as_reported"].startswith("1969")]
    naval = [row for row in attacks if row["source_series"] == "CONGA"
             and row["local_date_derived"].startswith("1969")]

    def keys(rows, date_field):
        return {(row["province_as_reported"], row[date_field]) for row in rows
                if row["province_as_reported"]}

    overlap = keys(ground, "start_date_as_reported") & keys(naval, "local_date_derived")
    paired_ground = sum((row["province_as_reported"], row["start_date_as_reported"]) in overlap for row in ground)
    paired_naval = sum((row["province_as_reported"], row["local_date_derived"]) in overlap for row in naval)
    ordered = sorted(naval, key=lambda row: row["start_date_as_reported"] + row["start_clock_as_reported"])
    clocks = [
        datetime.fromisoformat(row["start_date_as_reported"] + "T" + row["start_clock_as_reported"])
        for row in ordered
    ]
    ties = Counter(clocks)
    gaps = []
    for (earlier_clock, earlier), (later_clock, later) in pairwise(zip(clocks, ordered)):
        if ties[earlier_clock] > 1 or ties[later_clock] > 1:
            continue
        start = earlier["province_as_reported"]
        end = later["province_as_reported"]
        if not start or not end or start == end:
            continue
        before, after = ordnance_profile(earlier), ordnance_profile(later)
        if before and before == after and all(code and caliber for code, caliber in before):
            gaps.append((later_clock - earlier_clock).total_seconds() / 60)

    return {
        "attack_catalog_by_year": {
            year: {series: counts[year, series] for series in ("VNDBA", "CONGA")}
            for year in sorted({year for year, _ in counts})
        },
        "1969_provinces_seen_in_both_sources": len(
            {row["province_as_reported"] for row in ground if row["province_as_reported"]}
            & {row["province_as_reported"] for row in naval if row["province_as_reported"]}
        ),
        "1969_province_days_in_both_sources_using_derived_naval_local_date": len(overlap),
        "1969_attacks_in_shared_province_days_ground": paired_ground,
        "1969_attacks_in_shared_province_days_naval": paired_naval,
        "1969_naval_consecutive_unique_start_different_province_same_ordnance_profile": {
            "within_60_minutes": sum(gap <= 60 for gap in gaps),
            "within_120_minutes": sum(gap <= 120 for gap in gaps),
            "exactly_120_minutes": gaps.count(120),
        },
    }


def afghanistan(directory):
    sample = csv_rows(directory / "matched-window-sample.csv")
    reviewed = csv_rows(directory / "matched-window-context-check.csv")
    audit = json.loads((directory / "matched-window-audit.json").read_text(encoding="utf-8"))
    counts = Counter()
    for item in audit["strata"]:
        counts[item["province"], item["report_type"], "all"] += item["reports_in_window"]
        if item["category_group"] == "narrow attack":
            counts[item["province"], item["report_type"], "narrow"] += item["reports_in_window"]
    return {
        "sample_reports": len(sample),
        "manually_reviewed_reports": len(reviewed),
        "reports_in_window": [
            {"province": province, "report_label": label,
             "total": counts[province, label, "all"], "narrow_attack": counts[province, label, "narrow"]}
            for province, label in sorted({(province, label) for province, label, _ in counts})
        ],
    }


def sarajevo(path):
    observations = csv_rows(path)
    focal = {"ARBiH", "VRS"}
    attacks = {"fire", "ground action", "detonations", "detonation"}
    timing_roles = {"occurrence", "daypart"}
    eligible = [
        row for row in observations if row["actor"] in focal and row["action"] in attacks
        and row["time_role"] in timing_roles and row["attribution_status"] == "reported"
    ]
    return {
        "observations": len(observations),
        "occurrence_clock_observations": sum(row["time_role"] == "occurrence" for row in observations),
        "daypart_observations": sum(row["time_role"] == "daypart" for row in observations),
        "provisionally_eligible_observations_by_side_and_clock_role": [
            {"observation_id": row["observation_id"], "side": row["actor"], "clock_role": row["time_role"]}
            for row in eligible
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vietnam_attack_catalog", type=Path)
    parser.add_argument("research", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    subdaily = args.research / "subdaily"
    findings = {
        "vietnam": vietnam(args.vietnam_attack_catalog),
        "afghanistan": afghanistan(subdaily / "afghanistan"),
        "sarajevo": sarajevo(subdaily / "sarajevo/february-1994-reviewed-observations.csv"),
    }
    args.output.write_text(json.dumps(findings, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
