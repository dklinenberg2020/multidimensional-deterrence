"""Build a two-source Vietnam attack-incidence catalog for comparison with Berman et al."""

import argparse
from collections import Counter
import json
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
import pyreadr


GROUND_TYPES = {
    "Ambused": "ambush",
    "Assassinated": "assassination",
    "Assaulted": "assault",
    "Attacked": "attack_unspecified",
    "Bombed": "bombing",
    "Conducted Harrassing Fire": "harassing_fire",
    "Detonated Explosives": "explosive_detonation",
    "Fired On": "fire_unspecified",
    "Murdered": "deliberate_killing",
    "Sabatoged With Exp": "explosive_sabotage",
    "Threw Grenade At": "grenade_attack",
}
CONGA_CONTROL = [
    "mission_firing_date", "mission_start_time_day", "mission_start_time",
    "mission_end_time_day", "mission_end_time", "ship_uic", "series_number",
]
CONGA_TARGET = ["target_type_code", "complete_target_mgrs", "province_code", "lat", "lng"]
ORDNANCE = ["ordnance_subset_number", "ordnance_type_code", "ordnance_caliber_expended", "ordnance_quantity_expended"]
LOSSES = ["enemy_loss_subset_number", "enemy_loss_code", "enemy_loss_quantity", "enemy_loss_units",
          "target_damaged_or_destroyed", "number_enemy_personnel_killed"]
SHIP_CASUALTIES = ["number_friendly_personnel_killed", "number_friendly_personnel_wounded"]
# Require evidence of destructive ordnance. Ambiguous codes remain in the payload
# when another documented code qualifies the mission.
DESTRUCTIVE_CODES = {"HE", "HEPD", "HECVT", "AP", "RAP", "ICM"}
SOUTH_VIETNAM_CLOCK = ZoneInfo("Asia/Ho_Chi_Minh")
SOURCES = {
    "VNDBA": "https://github.com/gl-smith/VietnamWarData/releases/download/v1.0.0/vietwar_vndba.rds",
    "CONGA": "https://github.com/gl-smith/VietnamWarData/releases/download/v1.0.0/vietwar_conga.rds",
}


def ground_attacks(path):
    data = pd.read_csv(path, dtype={"master_event_id": str, "record_id": str}, low_memory=False)
    if data["master_event_id"].isna().any() or not data["master_event_id"].is_unique:
        raise ValueError("Expected unique populated VNDBA master IDs")
    keep = (
        data["aggressor_side"].eq("Enemy")
        & data["n_actions_initiated_same_day"].eq(1)
        & data["enemy_incident_type"].isin(GROUND_TYPES)
    )
    rows = data.loc[keep].copy()
    output = pd.DataFrame({
        "attack_id": "VNDBA:" + rows["master_event_id"],
        "source_series": "VNDBA",
        "source_id": rows["record_id"],
        "source_master_event_id": rows["master_event_id"],
        "initiating_side": rows["aggressor_side"],
        "attacker_as_reported": rows["aggressor_sub_group"],
        "target_as_reported": rows["enemy_incident_objective"],
        "attack_type": rows["enemy_incident_type"].map(GROUND_TYPES),
        "original_incident_type": rows["enemy_incident_type"],
        "original_action_category": rows["general_action_category"],
        "start_date_as_reported": rows["date"],
        "start_clock_as_reported": rows["reported_start"].str[:5],
        "source_clock_basis": "unspecified",
        "end_date_as_reported": rows["completion_date"],
        "end_clock_as_reported": rows["completion_time"],
        "positive_recorded_duration_minutes": rows["reported_positive_duration_minutes"],
        "duration_status": rows["duration_status"],
        "province_as_reported": rows["province"],
        "target_or_incident_latitude": rows["lat"],
        "target_or_incident_longitude": rows["lng"],
        "location_basis": "incident_coordinates",
        "source_row_count": 1,
        "same_source_location_start_rows": rows["same_province_start_clock_rows"],
        "source_url": SOURCES["VNDBA"],
    })
    for field in (
        "n_friendly_kia", "n_friendly_wia", "enemy_kia_confirmed", "enemy_wia_confirmed",
        "n_friendly_structures_lost", "n_enemy_structures_lost", "n_food_lost",
        "n_enemy_food_lost", "n_friendly_fuel_lost", "n_enemy_fuel_gallons_lost",
        "n_vehicles_lost_by_enemy", "n_enemy_vehicles_lost",
    ):
        output[f"vndba_{field}"] = rows[field]
    return output, {
        "input_rows": len(data),
        "selected": len(output),
        "selected_outside_strict_archival_category": int(rows["general_action_category"].ne("Attacks").sum()),
        "excluded_friendly_operation_rows": int(data["aggressor_side"].eq("Friendly").sum()),
        "excluded_enemy_types": data.loc[
            ~keep & data["aggressor_side"].eq("Enemy"), "enemy_incident_type"
        ].fillna("missing").value_counts().to_dict(),
    }


def serialize_details(group, columns):
    detail = group[columns].dropna(subset=[columns[0]]).drop_duplicates()
    return detail.to_json(orient="records") if not detail.empty else ""


def naval_attacks(path):
    raw = pyreadr.read_r(str(path))[None]
    raw["release_row"] = raw.index + 1
    date = pd.to_datetime(raw["mission_firing_date"])
    south = raw.loc[date.dt.year.between(1966, 1969) & raw["operation_type"].eq("Naval Gunfire - South Vietnam")].copy()
    start_minute = pd.to_timedelta(south["mission_start_time"].str.lower(), errors="coerce").dt.total_seconds() / 60
    end_minute = pd.to_timedelta(south["mission_end_time"].str.lower(), errors="coerce").dt.total_seconds() / 60
    south["duration"] = (south["mission_end_time_day"] - south["mission_start_time_day"]) * 1440 + end_minute - start_minute
    south["firing_start"] = pd.to_datetime(south["mission_firing_date"], utc=True) + pd.to_timedelta(start_minute, unit="min")
    controls = south.groupby(CONGA_CONTROL, sort=False, dropna=False).ngroups
    clock_eligible = (
        south["mission_start_time_day"].eq(south["firing_start"].dt.day)
        & start_minute.between(2, 1439)
        & start_minute.ne(961)
        & end_minute.between(0, 1440)
        & south["duration"].between(0, 60)
    )
    records = []
    excluded = Counter()
    for key, group in south.loc[clock_eligible].groupby(CONGA_CONTROL, sort=False, dropna=False):
        shot = group.iloc[0]
        if pd.isna(shot["ship_uic"]) or pd.isna(shot["series_number"]):
            excluded["missing_ship_or_series"] += 1
            continue
        if group[CONGA_TARGET].nunique().gt(1).any():
            excluded["conflicting_target"] += 1
            continue
        with pd.option_context("future.no_silent_downcasting", True):
            target = group[CONGA_TARGET + ["ship_name", *SHIP_CASUALTIES]].bfill().iloc[0]
        coordinates = pd.notna(target["lat"]) and pd.notna(target["lng"])
        if coordinates and not (8.2 <= target["lat"] <= 17.2 and 104 <= target["lng"] <= 110):
            excluded["coordinates_outside_south_vietnam_screen"] += 1
            continue
        province = pd.notna(target["province_code"]) and target["province_code"] not in {"Unknown", "DMZ"}
        if not (coordinates or province):
            excluded["missing_target_location"] += 1
            continue
        if pd.isna(target["target_type_code"]) or target["target_type_code"] in {"Illumination", "Unknown", "Other"}:
            excluded["missing_or_ineligible_target_type"] += 1
            continue
        ordnance = group[ORDNANCE].dropna(subset=[ORDNANCE[0]]).drop_duplicates()
        if ordnance[ORDNANCE[0]].duplicated().any():
            excluded["conflicting_ordnance_subset"] += 1
            continue
        qualifying = ordnance[ORDNANCE[1]].isin(DESTRUCTIVE_CODES) & ordnance[ORDNANCE[3]].gt(0)
        if not qualifying.any():
            excluded["no_documented_destructive_ordnance"] += 1
            continue
        started = shot["firing_start"]
        ended = started + pd.Timedelta(minutes=float(shot["duration"]))
        local = started.tz_convert(SOUTH_VIETNAM_CLOCK)
        if local.year > 1969:
            excluded["local_date_outside_window"] += 1
            continue
        source_id = "|".join(str(part) for part in key)
        records.append({
            "attack_id": f"CONGA:{source_id}",
            "source_series": "CONGA",
            "source_id": source_id,
            "source_first_release_row": int(shot["release_row"]),
            "initiating_side": "Friendly",
            "attacker_as_reported": target["ship_name"],
            "target_as_reported": target["target_type_code"],
            "attack_type": "naval_gunfire",
            "original_action_category": shot["operation_type"],
            "start_date_as_reported": started.strftime("%Y-%m-%d"),
            "start_clock_as_reported": started.strftime("%H:%M"),
            "source_clock_basis": "UTC",
            "end_date_as_reported": ended.strftime("%Y-%m-%d"),
            "end_clock_as_reported": ended.strftime("%H:%M"),
            "local_date_derived": local.strftime("%Y-%m-%d"),
            "local_clock_derived": local.strftime("%H:%M"),
            "positive_recorded_duration_minutes": shot["duration"] or None,
            "duration_status": "positive_reported_duration" if shot["duration"] else "identical_reported_clocks",
            "province_as_reported": target["province_code"] if province else None,
            "target_or_incident_latitude": target["lat"],
            "target_or_incident_longitude": target["lng"],
            "location_basis": "target_coordinates" if coordinates else "reported_target_province",
            "rounds_of_qualifying_ordnance": int(ordnance.loc[qualifying, ORDNANCE[3]].sum()),
            "conga_ordnance_details": ordnance.to_json(orient="records"),
            "conga_reported_enemy_loss_details": serialize_details(group, LOSSES),
            "conga_ship_personnel_killed": target[SHIP_CASUALTIES[0]] if group[SHIP_CASUALTIES[0]].nunique() <= 1 else None,
            "conga_ship_personnel_wounded": target[SHIP_CASUALTIES[1]] if group[SHIP_CASUALTIES[1]].nunique() <= 1 else None,
            "source_row_count": len(group),
            "source_url": SOURCES["CONGA"],
        })
    output = pd.DataFrame(records)
    if output.empty:
        raise ValueError("No CONGA controls matched the incident screen")
    site = output["province_as_reported"].fillna("") + "|" + (
        output["target_or_incident_latitude"].astype("string").fillna("") + ","
        + output["target_or_incident_longitude"].astype("string").fillna("")
    )
    output["same_source_location_start_rows"] = output.groupby(
        [site, "start_date_as_reported", "start_clock_as_reported"]
    )["attack_id"].transform("size")
    return output, {
        "release_rows": len(raw),
        "south_vietnam_1966_1969_input_rows": len(south),
        "south_vietnam_1966_1969_control_keys": controls,
        "control_keys_passing_clock_screen": len(records) + sum(excluded.values()),
        "excluded_after_clock_screen": dict(excluded),
        "selected": len(output),
        "selected_with_coordinates": int(output["target_or_incident_latitude"].notna().sum()),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vndba", type=Path)
    parser.add_argument("conga", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    ground, ground_audit = ground_attacks(args.vndba)
    naval, naval_audit = naval_attacks(args.conga)
    output = pd.concat([ground, naval], ignore_index=True)
    if not output["attack_id"].is_unique:
        raise ValueError("Attack IDs are not unique")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    output.sort_values(["source_series", "start_date_as_reported", "start_clock_as_reported", "attack_id"]).to_csv(
        args.output, index=False,
    )
    output["year"] = output["local_date_derived"].fillna(output["start_date_as_reported"]).str[:4]
    print(json.dumps({
        "VNDBA": ground_audit,
        "CONGA": naval_audit,
        "combined_rows": len(output),
        "by_year_and_source": output.groupby(["year", "source_series"]).size().unstack(fill_value=0).to_dict("index"),
        "by_source_and_attack_type": output.groupby(["source_series", "attack_type"]).size().unstack(fill_value=0).to_dict("index"),
    }, indent=2))


if __name__ == "__main__":
    main()
