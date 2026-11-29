"""Join the Vietnam 1969 clock-screened VNDBA sample to the component release."""

import argparse
import json
from pathlib import Path

import pandas as pd
import pyreadr

from audit_priority_timing import vietnam_clock_overlap
from audit_vietnam_ordering import LOSS_FIELDS


FIELDS = [
    "start_time", "completion_date", "completion_time", "initiating_side",
    "n_actions_initiated_same_day", "n_friendly_kia", "n_friendly_wia",
    "enemy_kia_confirmed", "enemy_wia_confirmed", *LOSS_FIELDS,
    "friendly_structures_lost_type", "enemy_structure_lost_type",
    "enemy_incident_type", "enemy_incident_objective",
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tidy_csv", type=Path)
    parser.add_argument("source_directory", type=Path)
    parser.add_argument("output_csv", type=Path)
    args = parser.parse_args()
    overlap = vietnam_clock_overlap(args.tidy_csv)
    selection = overlap.loc[overlap["year"].eq("1969") & overlap["archive_series"].eq("VNDBA")].copy()
    selection["master_event_id"] = selection["incident_id"].str.rsplit(":", n=1).str[-1]
    archive = pyreadr.read_r(str(args.source_directory / "vietwar_ground_combat.rds"))[None]
    origin = archive.loc[archive["data_file_origin"].eq("VNDBA"), ["master_event_id", "record_id", "lat", "lng"]]
    selection = selection.merge(origin, on="master_event_id", how="left", validate="one_to_one")
    if selection["record_id"].isna().any():
        raise ValueError("A tidy incident could not be traced to a master record")
    component = pyreadr.read_r(str(args.source_directory / "vietwar_vndba.rds"))[None]
    keys = ["record_id", "date"]
    original = component.rename(columns={"sitrep_number": "record_id", "start_date": "date"})
    original["date"] = pd.to_datetime(original["date"], errors="coerce").dt.strftime("%Y-%m-%d")
    original = original[keys + FIELDS].dropna(subset=keys)
    duplicate_key = original.duplicated(keys, keep=False)
    data = selection.merge(original.loc[~duplicate_key], on=keys, how="left", validate="one_to_one", indicator=True)
    data["component_link"] = data.pop("_merge").map({"both": "linked", "left_only": "unresolved"})
    linked = data["component_link"].eq("linked")
    exact_clock = data["event_time"].str[:5].eq(data["start_time"]) & linked
    exact_side = data["actor_reported"].eq(data["initiating_side"]) & linked
    data = data.sort_values(["date", "place", "event_time", "master_event_id"])
    data.to_csv(args.output_csv, index=False, compression="infer")
    positive = data[LOSS_FIELDS].apply(pd.to_numeric, errors="coerce").gt(0)
    structures = positive[["n_friendly_structures_lost", "n_enemy_structures_lost"]]
    action_count = pd.to_numeric(data["n_actions_initiated_same_day"], errors="coerce")
    print(json.dumps({
        "screened_rows": len(data),
        "sides": data["actor_reported"].value_counts().to_dict(),
        "unique_component_matches": int(linked.sum()),
        "matching_component_start_clocks": int(exact_clock.sum()),
        "matching_component_initiating_sides": int(exact_side.sum()),
        "any_positive_structure_loss": int(structures.any(axis=1).sum()),
        "positive_structure_loss_by_side": structures.sum().to_dict(),
        "any_positive_selected_material_loss": int(positive.any(axis=1).sum()),
        "any_positive_selected_nonweapons_loss": int(
            positive[[name for name in LOSS_FIELDS if "weapons" not in name]].any(axis=1).sum()
        ),
        "action_counter_equal_to_one_by_side": data.loc[
            action_count.eq(1), "actor_reported"
        ].value_counts().to_dict(),
        "action_counter_greater_than_one": int(action_count.gt(1).sum()),
        "action_counter_missing_or_nonnumeric": int(action_count.isna().sum()),
    }, indent=2))


if __name__ == "__main__":
    main()
