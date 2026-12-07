"""Inventory all War Diary report types in a fixed Helmand window and audit a full day."""

import argparse
from collections import Counter
import csv
from datetime import date, datetime, timedelta
from difflib import SequenceMatcher
import json
from pathlib import Path
import re

from audit_afghan_war_diary import ACTION_TYPES, ATTACK_CANDIDATE_CATEGORIES
from audit_afghan_narrative_clocks import contexts
from sample_afghan_matched_windows import WINDOW_END, WINDOW_START, boundaries, digest, province_at


PILOT_START = date(2009, 7, 1)
PILOT_END = PILOT_START + timedelta(days=6)
DAY = PILOT_START.isoformat()
EVIDENCE_TYPES = {"attack", "warning_fire", "hazard_only", "unknown_explosion"}
EXCERPT_TYPES = {
    "occurrence_candidate", "header_or_template_clock", "status_or_reporting_context",
    "no_relevant_clock_in_excerpt", "ambiguous_or_mixed_role",
}
TIMING_TYPES = {"opening_unclocked", "occurrence_candidate", "later_status_only", "delayed_report"}


def read_week(source, geometry):
    week = []
    quarter = Counter()
    with source.open(newline="", encoding="utf-8") as stream:
        for number, raw in enumerate(csv.reader(stream), 1):
            if len(raw) != 32:
                raise ValueError(f"Source row {number} has {len(raw)} fields")
            timestamp = datetime.fromisoformat(raw[1])
            if not WINDOW_START <= timestamp.date() <= WINDOW_END:
                continue
            try:
                x, y = float(raw[24]), float(raw[23])
            except ValueError:
                continue
            if not province_at(x, y, geometry):
                continue
            quarter[raw[2], raw[3]] += 1
            if PILOT_START <= timestamp.date() <= PILOT_END:
                week.append((number, timestamp.date().isoformat(), raw))
    return week, quarter


def duplicate_flags(week):
    tracking = Counter(raw[4].strip() for _, _, raw in week if raw[4].strip())
    narrative = Counter(" ".join(raw[6].casefold().split()) for _, _, raw in week if raw[6].strip())
    return tracking, narrative


def read_csv(path):
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def sample_review(source, directory):
    sample = read_csv(directory / "matched-window-sample.csv")
    core = read_csv(directory / "matched-window-context-check.csv")
    excerpts = read_csv(directory / "matched-window-excerpt-review.csv")
    possible_duplicates = read_csv(directory / "matched-window-overlap-checks.csv")
    expected = {row["source_row"] for row in sample}
    reviewed = [row["source_row"] for row in core + excerpts]
    if set(reviewed) != expected or len(reviewed) != len(expected):
        raise ValueError("Every sample report must have exactly one primary review disposition")
    if any(row["excerpt_disposition"] not in EXCERPT_TYPES for row in excerpts):
        raise ValueError("Unknown sample review classification")

    needed = {row[key] for row in possible_duplicates for key in ("source_row_a", "source_row_b")}
    if not needed <= expected:
        raise ValueError("Overlap check refers to a report outside the sample")
    with source.open(newline="", encoding="utf-8") as stream:
        raw = {
            str(i): row for i, row in enumerate(csv.reader(stream), 1) if str(i) in needed
        }
    similarities = []
    for row in possible_duplicates:
        left = raw[row["source_row_a"]]
        right = raw[row["source_row_b"]]
        tokens = [re.findall(r"\w+", item[6].casefold()) for item in (left, right)]
        similarity = SequenceMatcher(None, *tokens, autojunk=False).ratio()
        similarities.append({
            "source_rows": [int(row["source_row_a"]), int(row["source_row_b"])],
            "different_structured_clocks": left[1] != right[1],
            "different_report_types": left[2] != right[2],
            "narrative_token_similarity": round(similarity, 4),
        })
    return {
        "sample_reports": len(sample),
        "prior_full_context_reviews": len(core),
        "new_excerpt_reviews": len(excerpts),
        "excerpt_dispositions": dict(sorted(Counter(row["excerpt_disposition"] for row in excerpts).items())),
        "manually_flagged_shared_narratives": similarities,
    }


def audit(source, boundary, day_review):
    helmand = boundaries(boundary)
    week, quarter = read_week(source, {"Helmand": helmand["Helmand"]})
    tracking, narrative = duplicate_flags(week)
    by_date = Counter()
    by_type = Counter()
    by_category = Counter()
    for _, day, raw in week:
        by_date[day] += 1
        by_type[raw[2]] += 1
        by_category[raw[2], raw[3]] += 1

    reviewed = read_csv(day_review)
    day_source = {str(number): raw for number, day, raw in week if day == DAY}
    if len(reviewed) != len(day_source) or {row["source_row"] for row in reviewed} != day_source.keys():
        raise ValueError("Day review must cover each report exactly once")
    for row in reviewed:
        raw = day_source[row["source_row"]]
        if (row["report_type"], row["category"]) != (raw[2], raw[3]):
            raise ValueError(f"Report metadata mismatch on source row {row['source_row']}")
        if row["evidence"] not in EVIDENCE_TYPES or row["clock_status"] not in TIMING_TYPES:
            raise ValueError(f"Unknown review code on source row {row['source_row']}")
    pilot_observations = read_csv(day_review.parent / "helmand-clocked-attack-observations.csv")
    week_ids = {str(number): day for number, day, _ in week}
    observation_ids = {row["observation_id"] for row in pilot_observations}
    if len(observation_ids) != len(pilot_observations):
        raise ValueError("Duplicate pilot observation ID")
    for row in pilot_observations:
        if row["reported_date"] != week_ids[row["source_row"]]:
            raise ValueError(f"Pilot source date mismatch on {row['observation_id']}")
        datetime.strptime(row["reported_clock"], "%H:%M")
    occurrence = Counter(row["actor_side"] for row in pilot_observations if row["clock_role"] == "occurrence")
    return {
        "source_sha256": digest(source), "boundary_sha256": digest(boundary),
        "window_first_structured_date": PILOT_START.isoformat(),
        "window_last_structured_date": PILOT_END.isoformat(),
        "report_coordinate_assignment": "Helmand",
        "reports_by_structured_date": dict(sorted(by_date.items())),
        "week_total": len(week),
        "matched_window_sample_review": sample_review(source, day_review.parent),
        "week_reports_by_type": dict(sorted(by_type.items())),
        "week_reports_by_type_and_category": [
            {"type": kind, "category": category, "reports": count}
            for (kind, category), count in sorted(by_category.items())
        ],
        "week_reports_with_action_clock_cue": sum(bool(contexts(raw[6])["action_clock_cues"]) for _, _, raw in week),
        "selected_clock_contexts_transcribed": len(pilot_observations),
        "selected_occurrence_clock_observations_by_side": dict(sorted(occurrence.items())),
        "week_narrow_attack_labels_by_type": {
            kind: sum(count for (t, category), count in by_category.items()
                      if t == kind and category.casefold() in ATTACK_CANDIDATE_CATEGORIES)
            for kind in sorted(ACTION_TYPES)
        },
        "helmand_full_quarter_reports_all_types": sum(quarter.values()),
        "helmand_full_quarter_explosive_hazard_reports": sum(
            count for (kind, _), count in quarter.items() if kind == "Explosive Hazard"
        ),
        "helmand_full_quarter_ied_explosion_reports": quarter["Explosive Hazard", "IED Explosion"],
        "week_repeated_nonblank_tracking_numbers": sum(count > 1 for count in tracking.values()),
        "week_repeated_nonblank_normalized_narratives": sum(count > 1 for count in narrative.values()),
        "complete_day_context_review": {
            "structured_date": DAY, "reviewed_reports": len(reviewed),
            "reports_by_evidence_type": dict(sorted(Counter(row["evidence"] for row in reviewed).items())),
            "reports_with_attack_evidence_outside_enemy_friendly_report_types": sum(
                row["evidence"] == "attack" and row["report_type"] not in ACTION_TYPES for row in reviewed
            ),
            "reports_describing_attacks_by_both_sides": sum(row["attack_sides"] == "both" for row in reviewed),
            "attack_reports_by_clock_status": dict(sorted(Counter(
                row["clock_status"] for row in reviewed if row["evidence"] == "attack"
            ).items())),
            "attack_reports_with_positive_physical_damage": sum(
                row["evidence"] == "attack" and row["physical_damage"] == "reported_positive" for row in reviewed
            ),
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("boundary", type=Path)
    parser.add_argument("day_review", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.write_text(
        json.dumps(audit(args.source, args.boundary, args.day_review), indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
