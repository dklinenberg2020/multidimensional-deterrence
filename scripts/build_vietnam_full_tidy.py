"""Export every row of the Vietnam ground and naval releases without filtering."""

import argparse
from hashlib import file_digest
import json
from pathlib import Path

import pandas as pd
import pyreadr


SOURCES = {
    "VNDBA": "vietwar_vndba.rds",
    "CONGA": "vietwar_conga.rds",
    "GROUND_MASTER": "vietwar_ground_combat.rds",
}
CONTROL_FIELDS = [
    "mission_firing_date", "mission_start_time_day", "mission_start_time",
    "mission_end_time_day", "mission_end_time", "ship_uic", "series_number",
]


def load_source(path, source):
    with path.open("rb") as stream:
        digest = file_digest(stream, "sha256").hexdigest()
    frame = pyreadr.read_r(str(path))[None].reset_index(drop=True)
    frame.insert(0, "source_row", frame.index + 1)
    frame.insert(0, "source_row_id", source + ":" + frame["source_row"].astype(str))
    return frame, {"rows": len(frame), "original_columns": len(frame.columns) - 2, "input_sha256": digest}


def ground_records(frame):
    initiator = frame["initiating_side"]
    actor = frame["first_friendly_unit_service"].where(
        initiator.eq("Friendly"), frame["enemy_service_branch"].where(initiator.eq("Enemy"))
    )
    return frame[["source_row_id", "source_row"]].assign(
        source_series="VNDBA",
        row_unit="ground_reporting_record",
        source_record_id=frame["sitrep_number"],
        reported_date=frame["start_date"],
        date_role="incident_start_date",
        start_clock_raw=frame["start_time"],
        end_clock_raw=frame["completion_time"],
        reported_end_date=frame["completion_date"],
        clock_basis="unspecified",
        side_as_reported=frame["initiating_side"],
        actor_as_reported=actor,
        target_as_reported=frame["enemy_incident_objective"],
        category_as_reported=frame["enemy_general_action_category"],
        incident_type_as_reported=frame["enemy_incident_type"],
        friendly_operation_type_code=frame["friendly_operation_type_when_attacked"],
        operation_name_as_reported=frame["operation_name"],
        latitude=frame["lat"],
        longitude=frame["lng"],
        coordinate_role="reported_incident",
        reported_action_count=frame["n_actions_initiated_same_day"],
        friendly_killed_reported=frame["n_friendly_kia"],
        friendly_wounded_reported=frame["n_friendly_wia"],
        opposing_killed_reported=frame["enemy_kia_confirmed"],
        opposing_wounded_reported=frame["enemy_wia_confirmed"],
        casualty_scope="incident",
        friendly_structures_lost_reported=frame["n_friendly_structures_lost"],
        opposing_structures_lost_reported=frame["n_enemy_structures_lost"],
    )


def naval_clock(raw):
    parts = raw.astype("string").str.extract(r"^(?:(\d+)H )?(\d+)M (\d+)S$")
    hours = parts[0].fillna("0").str.zfill(2)
    minutes = parts[1].str.zfill(2)
    seconds = parts[2].str.zfill(2)
    formatted = hours + ":" + minutes + ":" + seconds
    return formatted.where(formatted.str.fullmatch(r"(?:[01]\d|2[0-3]):[0-5]\d:[0-5]\d|24:00:00", na=False))


def naval_records(frame):
    key = frame[CONTROL_FIELDS].astype("string").fillna("").agg("|".join, axis=1)
    return frame[["source_row_id", "source_row"]].assign(
        source_series="CONGA",
        row_unit="naval_reporting_detail_row",
        source_record_id=key.where(frame[CONTROL_FIELDS].notna().all(axis=1)),
        reported_date=frame["mission_firing_date"],
        date_role="mission_firing_date",
        start_clock_raw=frame["mission_start_time"],
        end_clock_raw=frame["mission_end_time"],
        reported_start_day_of_month=frame["mission_start_time_day"],
        reported_end_day_of_month=frame["mission_end_time_day"],
        clock_basis="UTC",
        actor_as_reported=frame["ship_name"],
        target_as_reported=frame["target_type_code"],
        category_as_reported=frame["operation_type"],
        operation_name_as_reported=frame["operation_supported"],
        province_as_reported=frame["province_code"],
        latitude=frame["lat"],
        longitude=frame["lng"],
        coordinate_role="reported_target",
        ordnance_subset_number=frame["ordnance_subset_number"],
        ordnance_code=frame["ordnance_type_code"],
        ordnance_caliber=frame["ordnance_caliber_expended"],
        ordnance_quantity_expended=frame["ordnance_quantity_expended"],
        loss_subset_number=frame["enemy_loss_subset_number"],
        loss_type=frame["enemy_loss_code"],
        loss_quantity=frame["enemy_loss_quantity"],
        loss_unit=frame["enemy_loss_units"],
        target_damage_as_reported=frame["target_damaged_or_destroyed"],
        friendly_killed_reported=frame["number_friendly_personnel_killed"],
        friendly_wounded_reported=frame["number_friendly_personnel_wounded"],
        opposing_killed_reported=frame["number_enemy_personnel_killed"],
        casualty_scope="friendly_ship_and_opposing_loss_detail",
    )


def export(source_dir, output):
    output.mkdir(parents=True, exist_ok=True)
    audit = {}
    combined_parts = []
    for source, filename in SOURCES.items():
        frame, audit[source] = load_source(source_dir / filename, source)
        frame.to_csv(output / f"vietnam-{source.lower().replace('_', '-')}-all-rows.csv", index=False)
        if source == "VNDBA":
            combined_parts.append(ground_records(frame))
        if source == "CONGA":
            combined_parts.append(naval_records(frame))
        del frame

    tidy = pd.concat(combined_parts, ignore_index=True).convert_dtypes()
    ground = tidy["source_series"].eq("VNDBA")
    for role in ("start", "end"):
        raw = tidy[f"{role}_clock_raw"].astype("string").str.strip()
        display = raw.where(raw.str.fullmatch(r"(?:[01]\d|2[0-3]):[0-5]\d|24:00", na=False))
        tidy[f"{role}_clock_display"] = (display + ":00").where(ground, naval_clock(raw))
    expected = sum(audit[source]["rows"] for source in ("VNDBA", "CONGA"))
    if len(tidy) != expected or not tidy["source_row_id"].is_unique:
        raise ValueError("Combined export did not retain one row per VNDBA and CONGA source row")
    tidy.to_csv(output / "vietnam-all-records-tidy.csv", index=False)
    audit["combined"] = {"rows": len(tidy), "source_series": tidy["source_series"].value_counts().to_dict()}
    (output / "row-counts-and-input-hashes.json").write_text(json.dumps(audit, indent=2) + "\n")
    print(json.dumps(audit, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_directory", type=Path)
    parser.add_argument("output_directory", type=Path)
    args = parser.parse_args()
    export(args.source_directory, args.output_directory)
