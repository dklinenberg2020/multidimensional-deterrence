"""Count reviewed action episodes and screen TIRSA for overlapping material damage."""

import argparse
from collections import Counter
import csv
from datetime import date, timedelta
import json
from pathlib import Path
import re

import pyreadr


SIDES = ("allied", "opposing")


def read_rows(path):
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def counts(rows, dispositions):
    return {side: len({
        (row["date"], row["episode"])
        for row in rows
        if row["side"] == side and row["type"] == "fire" and row["disposition"] in dispositions
    }) for side in SIDES}


def window_audit(rows, coverage):
    timed = counts(rows, {"active"})
    inclusive = counts(rows, {"active", "bound"})
    by_day = {}
    for record in coverage:
        day = record["date"]
        reports = [row for row in rows if row["date"] == day]
        by_day[day] = {
            "coverage_scope": record["coverage_scope"],
            "reviewed_observations": len(reports),
            "active_fire_episodes": counts(reports, {"active"}),
            "fire_episodes_including_bounds": counts(reports, {"active", "bound"}),
            "summary_no_significant_activity": any(row["type"] == "quiet_statement" for row in reports),
            "message_fire_report": any(
                row["type"] in {"fire", "contact"} and row["side"] != "none" for row in reports
            ),
        }
    return {
        "days": len(coverage),
        "dated_battalion_digest_days": sum(
            record["coverage_scope"] == "battalion_digest" for record in coverage
        ),
        "reviewed_source_observations": len(rows),
        "observation_clock_bases": dict(Counter(row["clock_basis"] or "none" for row in rows)),
        "original_scan_cross_checks": sum(bool(row["checked_original_pdf"]) for row in rows),
        "observations_transcribed_directly_from_original": sum(
            not row["source_pdf"].startswith("S_") for row in rows
        ),
        "active_fire_episodes_by_side": timed,
        "fire_episodes_including_bounds_by_side": inclusive,
        "both_sides_active_on_same_day": sum(
            all(day["active_fire_episodes"].values()) for day in by_day.values()
        ),
        "both_sides_including_bounds_on_same_day": sum(
            all(day["fire_episodes_including_bounds"].values()) for day in by_day.values()
        ),
        "days_without_reviewed_attributable_fire_even_with_bounds": sum(
            not any(day["fire_episodes_including_bounds"].values()) for day in by_day.values()
        ),
        "days_summary_no_significant_activity": sum(
            day["summary_no_significant_activity"] for day in by_day.values()
        ),
        "days_summary_no_significant_activity_but_message_fire_or_contact": [
            day for day, stats in by_day.items()
            if stats["summary_no_significant_activity"] and stats["message_fire_report"]
        ],
        "explicit_quiet_location_observations": sum(row["type"] == "quiet_location" for row in rows),
        "explicit_no_action_observations": sum(row["type"] == "no_action" for row in rows),
        "by_day": by_day,
    }


def tirsa_audit(path, days):
    source = pyreadr.read_r(str(path))[None]
    local = source.loc[source["date"].isin(days) & source["province"].isin({"Pleiku", "Kontum"})]
    valid_clock = local["time_of_day"].str.fullmatch(r"(?:[01]\d|2[0-3]):[0-5]\d", na=False)
    damage = {"damaged", "destroyed"}
    primary = local["enemy_action_code"].str.lower().isin(damage)
    secondary = local["enemy_action_code2"].str.lower().isin(damage)
    fields = [
        "incident_id", "date", "province", "time_of_day", "utm_coordinates", "near_indicator",
        "enemy_objective_code", "enemy_action_code", "count_of_killed_wounded_damaged_or_destroyed",
        "enemy_objective_code2", "enemy_action_code2", "count_of_killed_wounded_damaged_or_destroyed2",
    ]
    return {
        "input_rows_all_years": len(source),
        "province_window_source_rows": len(local),
        "numeric_clocks_00_00_through_23_59": int(valid_clock.sum()),
        "source_rows_with_damaged_or_destroyed_action_code": local.loc[
            primary | secondary, fields
        ].fillna("").to_dict("records"),
        "duplicate_rows_by_date_province_clock_grid_and_primary_codes": int(local.duplicated([
            "date", "province", "time_of_day", "utm_coordinates", "enemy_objective_code", "enemy_action_code"
        ]).sum()),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("review", type=Path)
    parser.add_argument("tirsa_rds", type=Path)
    args = parser.parse_args()

    observations = read_rows(args.review / "observations.csv")
    coverage = read_rows(args.review / "day-coverage.csv")
    sources = {row["file"]: int(row["pages"]) for row in read_rows(args.review.parent / "source-register.csv")}
    expected_days = {
        (date(1969, month, 1) + timedelta(days=offset)).isoformat()
        for month in (1, 2) for offset in range(14)
    }
    days = {row["date"] for row in coverage}
    if days != expected_days or len(coverage) != len(days):
        raise ValueError("The coverage register must contain the two prespecified complete blocks.")
    if len(observations) != len({row["observation_id"] for row in observations}):
        raise ValueError("Duplicate observation ID")
    for row in observations:
        if row["date"] not in days or not 1 <= int(row["pdf_page"]) <= sources[row["source_pdf"]]:
            raise ValueError(f"Invalid observation date or PDF page {row['observation_id']}")
        if row["clock"] and not re.fullmatch(r"(?:[01]\d|2[0-3]):[0-5]\d", row["clock"]):
            raise ValueError(f"Invalid clock {row['observation_id']}")
        if row["checked_original_pdf"] and not (
            1 <= int(row["checked_original_page"]) <= sources[row["checked_original_pdf"]]
        ):
            raise ValueError(f"Invalid original PDF page {row['observation_id']}")

    totals = window_audit(observations, coverage)
    per_month = {}
    for month in ("01", "02"):
        block_rows = [row for row in observations if row["date"][5:7] == month]
        block_days = [row for row in coverage if row["date"][5:7] == month]
        block = window_audit(block_rows, block_days)
        del block["by_day"]
        per_month[month] = block

    available_filename_days = sum(
        ((date(1969, month + 1, 1) - date(1969, month, 1)).days)
        for month in (1, 2, 3, 4, 5, 6, 7, 9)
    )
    report = {
        "combined": totals,
        "monthly_blocks": per_month,
        "illustrative_filename_span_projection": {
            "calendar_days_from_daily_pdf_filenames": available_filename_days,
            "active_rate_projection_by_side": {
                side: round(count * available_filename_days / len(days), 1)
                for side, count in totals["active_fire_episodes_by_side"].items()
            },
            "inclusive_rate_projection_by_side": {
                side: round(count * available_filename_days / len(days), 1)
                for side, count in totals["fire_episodes_including_bounds_by_side"].items()
            },
        },
        "tirsa": tirsa_audit(args.tirsa_rds, days),
    }
    (args.review / "audit.json").write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
