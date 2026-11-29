"""Build the VNDBA action table with independently parsed component fields."""

import argparse
import json
from pathlib import Path

import pandas as pd
import pyreadr

from extract_vndba_pilot import FIELDS
from audit_vietnam_ordering import LOSS_FIELDS


def build(source):
    master = pyreadr.read_r(str(source / "vietwar_ground_combat.rds"))[None]
    columns = [
        "master_event_id", "record_id", "initiation_date", "initiation_time", "aggressor_side",
        "aggressor_sub_group", "general_action_category", "prov_name", "lat", "lng",
    ]
    selected = master.loc[
        master["data_file_origin"].eq("VNDBA")
        & master["initiation_time"].between(1, 86399)
        & master["initiation_time"].mod(60).eq(0)
        & master["aggressor_side"].isin(["Enemy", "Friendly"])
        & master["prov_name"].notna()
        & master["outside_south_vietnam"].eq(0)
        & master["coord_over_ocean"].eq(0)
        & master["lat"].between(-90, 90)
        & master["lng"].between(-180, 180),
        columns,
    ].copy()
    del master
    selected = selected.rename(columns={"initiation_date": "date", "prov_name": "province"})
    selected["date"] = pd.to_datetime(selected["date"], errors="raise").dt.strftime("%Y-%m-%d")
    selected["reported_start"] = pd.to_timedelta(selected["initiation_time"], unit="s")
    selected["reported_start"] = selected["reported_start"].astype(str).str[-8:]
    keys = ["record_id", "date"]
    selected = selected.drop_duplicates(keys, keep=False)
    component = pyreadr.read_r(str(source / "vietwar_vndba.rds"))[None]
    component = component.rename(columns={"sitrep_number": "record_id", "start_date": "date"})[keys + FIELDS]
    component["date"] = pd.to_datetime(component["date"], errors="coerce").dt.strftime("%Y-%m-%d")
    component = component.dropna(subset=keys).drop_duplicates(keys, keep=False)
    matched = selected.merge(component, on=keys, validate="one_to_one")
    counts = pd.to_numeric(matched["n_actions_initiated_same_day"], errors="coerce")
    consistent = matched["reported_start"].str[:5].eq(matched["start_time"]) & matched["aggressor_side"].eq(
        matched["initiating_side"]
    )
    data = matched.loc[consistent & counts.eq(1)].copy()
    if not data["master_event_id"].is_unique:
        raise ValueError("Master event ID is duplicated")
    data = data.drop(columns=["start_time", "initiating_side", "initiation_time"]).sort_values(
        ["date", "province", "reported_start", "master_event_id"]
    )
    data["same_province_start_clock_rows"] = data.groupby(
        ["province", "date", "reported_start"]
    )["master_event_id"].transform("size")

    start = pd.to_datetime(data["date"] + " " + data["reported_start"], format="%Y-%m-%d %H:%M:%S")
    end = pd.to_datetime(
        data["completion_date"].astype("string") + " " + data["completion_time"].astype("string"),
        format="%Y-%m-%d %H:%M", errors="coerce",
    )
    duration_minutes = (end - start).dt.total_seconds().div(60)
    data["duration_status"] = "missing_or_invalid_completion"
    data.loc[duration_minutes.lt(0), "duration_status"] = "completion_before_start"
    data.loc[duration_minutes.eq(0), "duration_status"] = "identical_reported_clocks"
    data.loc[duration_minutes.gt(0), "duration_status"] = "positive_reported_duration"
    data["reported_positive_duration_minutes"] = duration_minutes.where(duration_minutes.gt(0)).astype("Int64")

    numeric = [
        "n_actions_initiated_same_day", "n_friendly_kia", "n_friendly_wia",
        "enemy_kia_confirmed", "enemy_wia_confirmed", *LOSS_FIELDS,
    ]
    data[numeric] = data[numeric].apply(pd.to_numeric, errors="raise").astype("Int64")
    positive = data[LOSS_FIELDS].gt(0)
    nonweapon = [name for name in LOSS_FIELDS if "weapons" not in name]
    by_year = data.assign(year=data["date"].str[:4]).groupby(
        ["year", "aggressor_side"]
    ).size().unstack(fill_value=0).reset_index()
    province_year = data.groupby(
        [data["date"].str[:4].rename("year"), "province", "aggressor_side"]
    ).size().unstack(fill_value=0)
    both_in_province_year = province_year.loc[province_year.gt(0).all(axis=1)]
    within_day = data.groupby(["province", "date"], sort=False)
    # Completion clocks are independent of ordering the reported starts.
    ordered_opposite_pair = (
        data["same_province_start_clock_rows"].eq(1)
        & within_day["same_province_start_clock_rows"].shift().eq(1)
        & data["aggressor_side"].ne(within_day["aggressor_side"].shift())
    )
    return data, {
        "eligible_master_serial_dates": len(selected),
        "unique_component_matches": len(matched),
        "matched_clock_and_side": int(consistent.sum()),
        "single_action_rows": len(data),
        "by_year_and_side": by_year.to_dict(orient="records"),
        "same_province_year_side_counts": both_in_province_year.groupby(level="year").sum().to_dict(orient="index"),
        "same_province_unique_clock_adjacent_opposite_side_pairs": (
            ordered_opposite_pair.groupby(data["date"].str[:4]).sum().to_dict()
        ),
        "rows_with_same_province_date_and_start_tie": int(data["same_province_start_clock_rows"].gt(1).sum()),
        "duration_status": data["duration_status"].value_counts().to_dict(),
        "recorded_positive_structure_loss": int(
            positive[["n_friendly_structures_lost", "n_enemy_structures_lost"]].any(axis=1).sum()
        ),
        "recorded_positive_nonweapon_loss": int(positive[nonweapon].any(axis=1).sum()),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_directory", type=Path)
    parser.add_argument("output_csv", type=Path)
    args = parser.parse_args()
    data, audit = build(args.source_directory)
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(args.output_csv, index=False, compression="infer")
    print(json.dumps(audit, indent=2))


if __name__ == "__main__":
    main()
