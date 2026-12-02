#!/usr/bin/env python3
"""Validate the page-linked transcription and export explicitly violent records."""

import argparse
import csv
import json
from collections import Counter, defaultdict
from datetime import date, time
from pathlib import Path

ATTACK_CATEGORIES = {"ambush", "attack", "bombardment", "counterfire", "killing"}
SIDES = {"FMLN", "Fuerza Armada"}


def audit(observations: Path, attacks_path: Path) -> dict:
    with observations.open(encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source)
        rows = list(reader)
        columns = reader.fieldnames
    ids = set()
    by_source = Counter()
    roles = Counter()
    actors = Counter()
    clocked_by_actor = Counter()
    attack_actors = Counter()
    dimensions = Counter()
    main_actors_by_place_day = defaultdict(set)
    attacking_actors_by_place_day = defaultdict(set)
    attacks = []
    clocked_attacks = 0
    for row in rows:
        key = row["observation_id"]
        if key in ids or None in row or any(value is None for value in row.values()):
            raise ValueError(f"Invalid or duplicate observation {key}")
        ids.add(key)
        start_date = date.fromisoformat(row["date_start"])
        if row["date_end"] and date.fromisoformat(row["date_end"]) < start_date:
            raise ValueError(f"Invalid date range on {key}")
        clocks = [time.fromisoformat(row[name]) for name in ("clock_start", "clock_end") if row[name]]
        if clocks != sorted(clocks):
            raise ValueError(f"Reversed clock interval on {key}")
        by_source[row["source_id"]] += 1
        roles[row["clock_role"]] += 1
        actor = row["actor"]
        actors[actor or "unknown"] += 1
        dimensions.update(value for value in row["dimension"].split(";") if value)
        occurrence = row["clock_role"] == "occurrence" and bool(row["clock_start"])
        if occurrence and actor in SIDES:
            clocked_by_actor[actor] += 1
            if not row["clock_flag"]:
                place_day = (row["date_start"], row["place"])
                main_actors_by_place_day[place_day].add(actor)
                if row["category"] in ATTACK_CATEGORIES:
                    attacking_actors_by_place_day[place_day].add(actor)
        if row["category"] in ATTACK_CATEGORIES:
            attacks.append(row)
            attack_actors[actor or "unknown"] += 1
            clocked_attacks += occurrence

    with attacks_path.open("w", encoding="utf-8", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=columns, lineterminator="\n")
        writer.writeheader()
        writer.writerows(attacks)
    return {
        "rows": len(rows),
        "rows_by_source": by_source,
        "rows_by_clock_role": roles,
        "occurrence_clock_by_main_actor": clocked_by_actor,
        "rows_by_actor": actors,
        "rows_with_clock_flag": sum(bool(row["clock_flag"]) for row in rows),
        "rows_by_dimension": dimensions,
        "attack_candidate_count": len(attacks),
        "attack_candidate_count_by_actor": attack_actors,
        "attack_candidates_with_occurrence_clock": clocked_attacks,
        "attack_categories": sorted(ATTACK_CATEGORIES),
        "distinct_start_dates": len({row["date_start"] for row in rows}),
        "place_days_with_occurrence_clock_for_both_main_actors": [
            {"date": day, "place": place}
            for (day, place), actors_present in sorted(main_actors_by_place_day.items())
            if actors_present == SIDES
        ],
        "place_days_with_clocked_attack_candidates_for_both_main_actors": [
            {"date": day, "place": place}
            for (day, place), actors_present in sorted(attacking_actors_by_place_day.items())
            if actors_present == SIDES
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("observations", type=Path)
    parser.add_argument("attack_candidates", type=Path)
    args = parser.parse_args()
    print(json.dumps(audit(args.observations, args.attack_candidates), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
