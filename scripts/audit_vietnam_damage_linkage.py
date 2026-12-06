"""Measure recorded damage and screen TIRSA proximity to VNDBA pair endpoints."""

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
import pyreadr

from audit_vndba_pair_coverage import CASUALTIES, MATERIAL, audit


WEAPONS = ["n_friendly_weapons_lost", "n_enemy_weapons_lost"]
PROPERTY = {
    "Bridge", "Road", "Dwelling", "Railway Facility", "Civ./Private Vehicle",
    "Civ. Commercial Vehicle", "Hosp/Med. Facility", "Civ./Hops/Med. Facility",
    "Chieu Hopspital", "Pagoda/Church", "Market",
}
CIVILIANS = {"Civilian", "Refugee"}


def endpoints(actions_path):
    pairs, _ = audit(actions_path)
    selected = pairs.loc[pairs["distance_km"].le(5) & pairs["gap_minutes"].le(60)]
    actions = pd.read_csv(actions_path, dtype={"master_event_id": str}, low_memory=False)
    parts = []
    for position in ("earlier", "later"):
        ids = selected[[f"{position}_id"]].rename(columns={f"{position}_id": "master_event_id"})
        part = ids.merge(actions, on="master_event_id", validate="one_to_one")
        parts.append(part.assign(position=position, year=part["date"].str[:4]))
    return pd.concat(parts, ignore_index=True)


def damage_counts(actions):
    rows = []
    for (year, position, side), group in actions.groupby(["year", "position", "aggressor_side"]):
        for field in CASUALTIES + MATERIAL + WEAPONS:
            values = group[field]
            rows.append({
                "year": year, "position": position, "side": side, "field": field,
                "endpoints": len(group), "missing": values.isna().sum(),
                "zero": values.eq(0).sum(), "positive": values.gt(0).sum(),
                "negative": values.lt(0).sum(),
            })
    return pd.DataFrame(rows)


def candidate_records(actions, tirsa):
    tirsa = tirsa.loc[tirsa["date"].astype(str).str.startswith("1969")].copy()
    for flag, objectives in [("property_damage", PROPERTY), ("civilian_harm", CIVILIANS)]:
        tirsa[flag] = False
        for suffix in ("", "2"):
            objective = tirsa[f"enemy_objective_code{suffix}"]
            action = tirsa[f"enemy_action_code{suffix}"].str.lower()
            amount = pd.to_numeric(
                tirsa[f"count_of_killed_wounded_damaged_or_destroyed{suffix}"], errors="coerce"
            )
            codes = {"damaged", "destroyed"} if flag == "property_damage" else {
                "wounded", "assassination, general", "assassination, selective", "killed",
            }
            tirsa[flag] |= objective.isin(objectives) & action.isin(codes) & amount.gt(0)

    tirsa["tirsa_clock"] = tirsa["time_of_day"].where(
        tirsa["time_of_day"].str.fullmatch(r"(?:[01]\d|2[0-3]):[0-5]\d", na=False)
    )
    tirsa["tirsa_lat"] = pd.to_numeric(tirsa["lat"], errors="coerce")
    tirsa["tirsa_lng"] = pd.to_numeric(tirsa["lng"], errors="coerce")
    tirsa["tirsa_minute"] = pd.to_timedelta(tirsa["tirsa_clock"] + ":00").dt.total_seconds() / 60
    tirsa = tirsa.dropna(subset=["province", "tirsa_lat", "tirsa_lng", "tirsa_minute"])
    tirsa = tirsa.loc[tirsa["utm_coordinates"].str.fullmatch(r"[A-Z]{2}\d{6,10}", na=False)]
    group = actions.loc[actions["year"].eq("1969")].copy()
    group["minute"] = pd.to_timedelta(group["reported_start"]).dt.total_seconds() / 60
    group = group.merge(tirsa.drop(columns=["lat", "lng"]), on=["date", "province"], validate="many_to_many")
    delta_lat = np.radians(group["tirsa_lat"] - group["lat"])
    delta_lng = np.radians(group["tirsa_lng"] - group["lng"])
    haversine = np.sin(delta_lat / 2) ** 2 + (
        np.cos(np.radians(group["lat"])) * np.cos(np.radians(group["tirsa_lat"]))
        * np.sin(delta_lng / 2) ** 2
    )
    candidates = group.assign(
        distance_km=2 * 6371.0088 * np.arcsin(np.sqrt(haversine.clip(0, 1))),
        clock_gap_minutes=(group["minute"] - group["tirsa_minute"]).abs(),
    )
    return candidates, len(tirsa)


def linkage_counts(actions, candidates):
    rows = []
    for km, minutes in [(1, 30), (5, 30), (5, 60), (10, 120)]:
        near = candidates.loc[candidates["distance_km"].le(km) & candidates["clock_gap_minutes"].le(minutes)]
        for location in ("all_grids", "referenced_hamlet"):
            subset = near if location == "all_grids" else near.loc[near["near_indicator"].eq(location)]
            for (position, side), endpoints in actions.loc[actions["year"].eq("1969")].groupby(
                ["position", "aggressor_side"]
            ):
                links = subset.loc[subset["position"].eq(position) & subset["aggressor_side"].eq(side)]
                counts = links.groupby("master_event_id").size()
                rows.append({
                    "distance_km": km, "minutes": minutes, "location": location,
                    "position": position, "side": side, "endpoints": len(endpoints),
                    "candidate_edges": len(links), "endpoints_with_candidate": counts.size,
                    "endpoints_with_multiple_candidates": counts.gt(1).sum(),
                    "endpoints_with_property_candidate": links.loc[links["property_damage"], "master_event_id"].nunique(),
                    "endpoints_with_civilian_harm_candidate": links.loc[links["civilian_harm"], "master_event_id"].nunique(),
                })
    return pd.DataFrame(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("actions", type=Path)
    parser.add_argument("tirsa", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(exist_ok=True, parents=True)
    actions = endpoints(args.actions)
    tirsa = pyreadr.read_r(str(args.tirsa))[None]
    damage_counts(actions).to_csv(args.output / "vndba-pair-damage-fields.csv", index=False)
    candidates, eligible_tirsa = candidate_records(actions, tirsa)
    linkage_counts(actions, candidates).to_csv(args.output / "vndba-tirsa-proximity.csv", index=False)
    diagnostics = {
        "tirsa_1969_rows": int(tirsa["date"].astype(str).str.startswith("1969").sum()),
        "tirsa_1969_rows_with_province_grid_coordinates_and_clock": eligible_tirsa,
        "same_province_day_candidate_edges": len(candidates),
        "endpoints_with_same_province_day_candidate": candidates["master_event_id"].nunique(),
        "minimum_distance_km_among_edges_within_two_hours": round(
            candidates.loc[candidates["clock_gap_minutes"].le(120), "distance_km"].min(), 3
        ),
    }
    if pd.isna(diagnostics["minimum_distance_km_among_edges_within_two_hours"]):
        diagnostics["minimum_distance_km_among_edges_within_two_hours"] = None
    (args.output / "vndba-tirsa-proximity-diagnostics.json").write_text(
        json.dumps(diagnostics, indent=2, allow_nan=False) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
