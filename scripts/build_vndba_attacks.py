"""Extract individual source-classified attacks from the linked VNDBA action file."""

import argparse
from collections import Counter
import csv
import gzip
import json
from pathlib import Path


CASUALTIES = ("n_friendly_kia", "n_friendly_wia", "enemy_kia_confirmed", "enemy_wia_confirmed")
STRUCTURES = ("n_friendly_structures_lost", "n_enemy_structures_lost")
NONWEAPON_LOSSES = (
    *STRUCTURES, "n_food_lost", "n_enemy_food_lost", "n_friendly_fuel_lost",
    "n_enemy_fuel_gallons_lost", "n_vehicles_lost_by_enemy", "n_enemy_vehicles_lost",
)


def build(actions, attacks):
    open_source = gzip.open if actions.suffix == ".gz" else open
    with open_source(actions, "rt", encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source)
        fields = reader.fieldnames
        rows = list(reader)
    ids = {row["master_event_id"] for row in rows}
    if len(ids) != len(rows) or "" in ids:
        raise ValueError("Expected a unique, populated master event ID on each action")

    classified = [row for row in rows if row["general_action_category"] == "Attacks"]
    selected = [
        row for row in classified
        if row["n_actions_initiated_same_day"] == "1"
        and row["enemy_incident_type"]
        and not row["enemy_incident_type"].casefold().startswith("aggregate")
    ]
    if not selected:
        raise ValueError("No single-action attack records found")
    clocks = Counter((row["province"], row["date"], row["reported_start"]) for row in selected)
    for row in selected:
        row["same_province_start_clock_attack_rows"] = clocks[
            row["province"], row["date"], row["reported_start"]
        ]

    attacks.parent.mkdir(parents=True, exist_ok=True)
    with attacks.open("w", encoding="utf-8", newline="") as target:
        writer = csv.DictWriter(
            target, fieldnames=[*fields, "same_province_start_clock_attack_rows"], lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(selected)

    def has_positive(row, columns):
        return any(row[name] and int(row[name]) > 0 for name in columns)

    return {
        "input_action_rows": len(rows),
        "input_action_rows_by_initiating_side": dict(Counter(row["aggressor_side"] for row in rows)),
        "source_attacks_category_rows": len(classified),
        "source_aggregate_labels_excluded": sum(
            row["enemy_incident_type"].casefold().startswith("aggregate") for row in classified
        ),
        "strict_attack_rows": len(selected),
        "attack_rows_by_initiating_side": dict(Counter(row["aggressor_side"] for row in selected)),
        "attack_rows_by_year": dict(sorted(Counter(row["date"][:4] for row in selected).items())),
        "attack_rows_by_source_incident_type": dict(Counter(row["enemy_incident_type"] for row in selected)),
        "attack_rows_with_reported_objective": sum(bool(row["enemy_incident_objective"]) for row in selected),
        "attack_rows_with_tied_clocks_in_full_action_file": sum(
            int(row["same_province_start_clock_rows"]) > 1 for row in selected
        ),
        "attack_rows_with_tied_clocks_in_attack_file": sum(
            row["same_province_start_clock_attack_rows"] > 1 for row in selected
        ),
        "positive_casualty_count": sum(has_positive(row, CASUALTIES) for row in selected),
        "positive_structure_loss": sum(has_positive(row, STRUCTURES) for row in selected),
        "positive_nonweapon_material_loss": sum(has_positive(row, NONWEAPON_LOSSES) for row in selected),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("actions", type=Path)
    parser.add_argument("attacks", type=Path)
    args = parser.parse_args()
    print(json.dumps(build(args.actions, args.attacks), indent=2))
