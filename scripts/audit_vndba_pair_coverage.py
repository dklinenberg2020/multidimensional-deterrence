"""Audit distance, time and recorded harm on adjacent VNDBA opposite-side starts."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd


CASUALTIES = ["n_friendly_kia", "n_friendly_wia", "enemy_kia_confirmed", "enemy_wia_confirmed"]
STRUCTURES = ["n_friendly_structures_lost", "n_enemy_structures_lost"]
MATERIAL = [
    *STRUCTURES, "n_food_lost", "n_enemy_food_lost", "n_friendly_fuel_lost",
    "n_enemy_fuel_gallons_lost", "n_vehicles_lost_by_enemy", "n_enemy_vehicles_lost",
]


def audit(path):
    data = pd.read_csv(path, dtype={"master_event_id": str}, low_memory=False)
    data = data.loc[data["date"].str[:4].isin(["1964", "1969"])].copy()
    data = data.sort_values(["date", "province", "reported_start", "master_event_id"])
    data["minute"] = pd.to_timedelta(data["reported_start"]).dt.total_seconds() / 60
    for name, fields in [("human", CASUALTIES), ("material", MATERIAL), ("structures", STRUCTURES)]:
        data[f"{name}_filled"] = data[fields].notna().all(axis=1)
        data[f"{name}_positive"] = data[fields].gt(0).any(axis=1)
    grouped = data.groupby(["province", "date"], sort=False)
    previous = grouped.shift()
    eligible = (
        data["same_province_start_clock_rows"].eq(1)
        & previous["same_province_start_clock_rows"].eq(1)
        & data["aggressor_side"].ne(previous["aggressor_side"])
    )
    later = data.loc[eligible].copy()
    earlier = previous.loc[eligible]
    latitude = np.radians(later["lat"])
    from_latitude = np.radians(earlier["lat"])
    delta_longitude = np.radians(later["lng"] - earlier["lng"])
    haversine = np.sin((latitude - from_latitude) / 2) ** 2 + (
        np.cos(latitude) * np.cos(from_latitude) * np.sin(delta_longitude / 2) ** 2
    )
    earlier_completion = pd.to_datetime(
        earlier["completion_date"].astype("string") + " " + earlier["completion_time"].astype("string"),
        errors="coerce",
    )
    later_start = pd.to_datetime(later["date"] + " " + later["reported_start"])
    earlier_start = pd.to_datetime(later["date"] + " " + earlier["reported_start"])
    pairs = pd.DataFrame({
        "year": later["date"].str[:4],
        "date": later["date"],
        "province": later["province"],
        "earlier_id": earlier["master_event_id"],
        "later_id": later["master_event_id"],
        "earlier_side": earlier["aggressor_side"],
        "later_side": later["aggressor_side"],
        "distance_km": 2 * 6371.0088 * np.arcsin(np.sqrt(haversine.clip(0, 1))),
        "gap_minutes": later["minute"] - earlier["minute"],
        "recorded_earlier_completion_at_or_after_later_start": earlier_completion.ge(later_start),
        "recorded_positive_earlier_duration_ends_before_later_start": (
            earlier_completion.gt(earlier_start) & earlier_completion.lt(later_start)
        ),
        "both_records_all_casualty_and_material_fields_filled": (
            earlier["human_filled"].eq(True) & earlier["material_filled"].eq(True)
            & later["human_filled"] & later["material_filled"]
        ),
        "pair_positive_human_and_material": (
            (earlier["human_positive"].eq(True) | later["human_positive"])
            & (earlier["material_positive"].eq(True) | later["material_positive"])
        ),
    })
    for prefix, endpoint in [("earlier", earlier), ("later", later)]:
        for name in ("human", "material", "structures"):
            pairs[f"{prefix}_{name}_positive"] = endpoint[f"{name}_positive"].eq(True)
    if not pairs["gap_minutes"].gt(0).all():
        raise ValueError("The retained starts must be strictly ordered.")

    rows = []
    for year, annual in pairs.groupby("year"):
        for distance, minutes in [(None, None), (25, None), (10, None), (5, None), (5, 120), (5, 60), (5, 30), (1, 60)]:
            selected = annual
            if distance is not None:
                selected = selected.loc[selected["distance_km"].le(distance)]
            if minutes is not None:
                selected = selected.loc[selected["gap_minutes"].le(minutes)]
            prior_material = selected["earlier_material_positive"]
            rows.append({
                "year": year,
                "maximum_distance_km": distance,
                "maximum_gap_minutes": minutes,
                "pairs": len(selected),
                "enemy_first": int(selected["earlier_side"].eq("Enemy").sum()),
                "both_records_damage_fields_filled": int(
                    selected["both_records_all_casualty_and_material_fields_filled"].sum()
                ),
                "earlier_positive_human": int(selected["earlier_human_positive"].sum()),
                "earlier_positive_material": int(prior_material.sum()),
                "earlier_positive_structure": int(selected["earlier_structures_positive"].sum()),
                "earlier_positive_human_and_material": int((prior_material & selected["earlier_human_positive"]).sum()),
                "pair_positive_human_and_material": int(selected["pair_positive_human_and_material"].sum()),
                "earlier_completion_at_or_after_later_start": int(
                    selected["recorded_earlier_completion_at_or_after_later_start"].sum()
                ),
                "earlier_positive_duration_ends_before_later_start": int(
                    selected["recorded_positive_earlier_duration_ends_before_later_start"].sum()
                ),
            })
    summary = pd.DataFrame(rows).astype({"maximum_distance_km": "Int64", "maximum_gap_minutes": "Int64"})
    return pairs, summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("actions", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(exist_ok=True, parents=True)
    pairs, summary = audit(args.actions)
    pairs.to_csv(args.output / "vietnam-adjacent-pairs.csv", index=False, float_format="%.6f")
    summary.to_csv(args.output / "vietnam-pair-coverage.csv", index=False)
