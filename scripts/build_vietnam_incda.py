#!/usr/bin/env python3
"""Build linked INCDA CSVs from NARA's public fixed-width files."""

import argparse
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from datetime import date
from itertools import pairwise
from pathlib import Path

# Label and width transcribed from INCDA.AR.LAY.HTML, excluding CRLF.
CONTROL = (("YEAR", 2), ("MONTH", 2), ("DAY", 2), ("INSEQ", 4), ("+PCN", 3))
LAYOUTS = {
    "FIX": CONTROL + (
        ("+SC0", 4), ("VSZ", 4), ("ILOC", 15), ("NOINC", 3), ("CAT", 1), ("TYPAC", 1),
        ("CNTRY", 2), ("REGION", 2), ("PROV", 2), ("ITIME", 4), ("TDATE", 6),
        ("TTIME", 4), ("INTFOR", 1), ("FORATK", 1), ("PLACE", 10), ("PLACD", 2),
    ),
    "PER1": CONTROL + (
        ("PSSQ1", 4), ("VSZ1", 4), ("NODES", 3), ("NODAM", 3), ("NOCAP", 3),
        ("LSEQ", 1), ("LNAT", 1), ("LOSCD", 1),
    ),
    "PER2": CONTROL + (
        ("PSSQ2", 4), ("VSZ2", 4), ("QTYRCD", 3), ("FORID", 20), ("SUPID", 20), ("TYPRCD", 2),
    ),
    "PER3": CONTROL + (
        ("PSSQ3", 4), ("VSZ3", 4), ("OSEQ", 1), ("ORIG", 10), ("ODTG", 10),
        ("MTYPE", 1), ("MSER", 5),
    ),
}
OUTPUTS = {"FIX": "incidents", "PER1": "damage", "PER2": "forces", "PER3": "messages"}
EXPECTED_ROWS = {"FIX": 21489, "PER1": 24395, "PER2": 12001, "PER3": 21394}
FORCES = dict(zip("ABCDEFGHIJKLMNOP", (
    "Army of the Republic of Vietnam", "Vietnam Air Force", "Vietnam Navy", "Vietnam Marine Corps",
    "Enemy", "Friendly", "Popular Forces", "Regional Forces", "South Vietnam civilian",
    "Territorial Forces", "Korean Forces", "United States Forces", "Government official",
    "JMC/ICCS member", "National Police", "North Vietnam civilian",
), strict=True))
FRIENDLY = frozenset("ABCDFGHJKLO")
ACTIONS = dict(zip("ABCDEFGHIJKLMNOPQRSTUV", (
    "Attack", "Attack by fire", "Ambush", "Sabotage", "Harassment", "Assassination",
    "Ground attack", "Air attack", "Ground-to-air attack", "Contact/incident", "Ground infiltration",
    "Engagement", "Cleared", "Explosion", "Burned", "Escape attempt", "Overrun", "Entered",
    "Resecured", "Sapper attack", "Unknown", "Kidnapped/abducted",
), strict=True))
CATEGORIES = dict(zip("ABCD", ("Major", "Minor", "Civilian", "Serious"), strict=True))
LOSS = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ12", (
    "M-48 tank", "Truck", "Artillery", "Armored patrol car", "Individual weapon",
    "Crew-served weapon", "Small arms", "UH-1H helicopter", "Helicopter", "PRC-25 radio",
    "12.7 machine gun", "Bridge", "M-41 tank", "House", "M-43 tank", "Personnel",
    "M-72 automatic weapon", "A-37 aircraft", "CH-47 aircraft", "L-19 aircraft",
    "OH-1A helicopter", "Oxen", "Petroleum (kiloliters)", "M-51 jeep", "155 mm howitzer",
    "Watercraft", "XM 202 rocket launcher", "XM 113 rocket launcher",
), strict=True))
ATTACK_TYPES = frozenset("ABCFGHIT")
FLAGGED_CLOCKS = {"0000", "0001", "1201", "1601"}
VALID_CLOCK = re.compile(r"(?:[01]\d|2[0-3])[0-5]\d")
COORDINATE = re.compile(r"\d{6}[NS]\d{7}[EW]")


def read_fixed(path, widths):
    rows = []
    record_width = sum(width for _, width in widths)
    with path.open(encoding="ascii", newline="") as source:
        for number, line in enumerate(source, start=1):
            raw = line.rstrip("\r\n")
            if len(raw) != record_width:
                raise ValueError(f"{path.name}:{number} expected {record_width} characters")
            values = {}
            offset = 0
            for name, width in widths:
                values[name] = raw[offset:offset + width].strip()
                offset += width
            values["incident_id"] = "incda-" + raw[:10]
            values["source_row"] = number
            rows.append(values)
    return rows


def iso_date(value):
    if not re.fullmatch(r"\d{6}", value):
        return ""
    try:
        return date(1900 + int(value[:2]), int(value[2:4]), int(value[4:])).isoformat()
    except ValueError:
        return ""


def clock_status(value):
    if not value:
        return "missing"
    if value == "2400":
        return "end_of_day_boundary"
    if value in FLAGGED_CLOCKS:
        return "patterned_or_boundary"
    return "usable_minute" if VALID_CLOCK.fullmatch(value) else "invalid"


def clock_text(value):
    return f"{value[:2]}:{value[2:]}" if VALID_CLOCK.fullmatch(value) else ""


def side(code):
    if code == "E":
        return "Enemy"
    return "Friendly" if code in FRIENDLY else ""


def write_table(path, rows, fieldnames=None):
    with path.open("w", encoding="utf-8", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=fieldnames or list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def ordering_screen(rows):
    groups = defaultdict(list)
    for row in rows:
        if (
            row["start_clock_status"] == "usable_minute"
            and {row["initiating_side"], row["attacked_side"]} == {"Enemy", "Friendly"}
            and COORDINATE.fullmatch(row["ILOC"])
            and row["ILOC"] != "000000N0000000E"
        ):
            minute = 60 * int(row["ITIME"][:2]) + int(row["ITIME"][2:])
            groups[row["incident_date"], row["ILOC"]].append((minute, row["initiating_side"]))
    mixed_groups = 0
    ordered_pairs = 0
    for values in groups.values():
        if len({actor for _, actor in values}) < 2:
            continue
        mixed_groups += 1
        minutes = Counter(minute for minute, _ in values)
        for (start, first), (end, second) in pairwise(sorted(values)):
            if first != second and minutes[start] == minutes[end] == 1 and end - start <= 30:
                ordered_pairs += 1
    return {"same_coded_coordinate_days_with_both_sides": mixed_groups,
            "adjacent_untied_opposing_starts_within_30_minutes": ordered_pairs}


def build(source, output):
    tables = {}
    for name, widths in LAYOUTS.items():
        path = source / f"INCDA.AR.{name}"
        rows = read_fixed(path, widths)
        if len(rows) != EXPECTED_ROWS[name]:
            raise ValueError(f"{path.name}: unexpected record count {len(rows)}")
        tables[name] = rows
    incidents = tables["FIX"]
    keys = {row["incident_id"] for row in incidents}
    if len(keys) != len(incidents):
        raise ValueError("Duplicate incident keys")
    joined = {}
    for name in ("PER1", "PER2", "PER3"):
        rows = tables[name]
        joined[name] = Counter(row["incident_id"] for row in rows)
        subset = "PSSQ" + name[-1]
        if len({(row["incident_id"], row["+PCN"], row[subset]) for row in rows}) != len(rows):
            raise ValueError(f"{name}: duplicate periodic keys")
        if not joined[name].keys() <= keys:
            raise ValueError(f"{name}: orphan rows")

    for row in incidents:
        row["incident_date"] = iso_date(row["YEAR"] + row["MONTH"] + row["DAY"])
        row["start_clock"] = clock_text(row["ITIME"])
        row["start_clock_status"] = clock_status(row["ITIME"])
        row["termination_date"] = iso_date(row["TDATE"])
        row["termination_clock"] = clock_text(row["TTIME"])
        row["initiating_force"] = FORCES.get(row["INTFOR"], "")
        row["attacked_force"] = FORCES.get(row["FORATK"], "")
        row["initiating_side"] = side(row["INTFOR"])
        row["attacked_side"] = side(row["FORATK"])
        row["incident_category"] = CATEGORIES.get(row["CAT"], "")
        row["action_type"] = ACTIONS.get(row["TYPAC"], "")
        for name, counts in joined.items():
            row[f"{OUTPUTS[name]}_row_count"] = counts[row["incident_id"]]

    damage_keys = {}
    for row in tables["PER1"]:
        row["loss_force"] = FORCES.get(row["LNAT"], "")
        row["loss_type"] = LOSS.get(row["LOSCD"], "")
        if any(row[field].isdecimal() and int(row[field]) > 0 for field in ("NODES", "NODAM", "NOCAP")):
            damage_keys.setdefault(row["LOSCD"], set()).add(row["incident_id"])

    attacks = [row for row in incidents if row["NOINC"] == "1" and row["TYPAC"] in ATTACK_TYPES]
    audit_years = {}
    for row in incidents:
        year = row["incident_date"][:4]
        group = audit_years.setdefault(year, Counter())
        group["incident_rows"] += 1
        group["screened_clock_rows"] += row["start_clock_status"] == "usable_minute"
        group["single_reported_incident"] += row["NOINC"] == "1"
        if {row["initiating_side"], row["attacked_side"]} == {"Enemy", "Friendly"}:
            actor = row["initiating_side"].lower()
            group[f"{actor}_vs_other_side_rows"] += 1
            if row["NOINC"] == "1" and row["start_clock_status"] == "usable_minute":
                group[f"{actor}_single_screened_clock"] += 1
                if row["TYPAC"] in ATTACK_TYPES:
                    group[f"{actor}_attack_candidate_screened_clock"] += 1

    output.mkdir(parents=True, exist_ok=True)
    for name, rows in tables.items():
        write_table(output / f"vietnam-incda-{OUTPUTS[name]}.csv", rows)
    write_table(output / "vietnam-incda-attack-candidates.csv", attacks, list(incidents[0]))

    dates = {row["incident_date"] for row in incidents}
    return {
        "data_sha256": {name: hashlib.sha256((source / f"INCDA.AR.{name}").read_bytes()).hexdigest() for name in tables},
        "rows": {OUTPUTS[name]: len(rows) for name, rows in tables.items()},
        "unique_incident_keys": len(keys),
        "start_date_min": min(dates),
        "start_date_max": max(dates),
        "start_dates_represented": len(dates - {""}),
        "incidents_with_detail": {OUTPUTS[name]: len(counts) for name, counts in joined.items()},
        "start_clock_status": Counter(row["start_clock_status"] for row in incidents),
        "excluded_clock_values": Counter(row["ITIME"] for row in incidents if row["start_clock_status"] != "usable_minute"),
        "attack_candidate_rows": len(attacks),
        "attack_candidate_rows_screened_clock": sum(row["start_clock_status"] == "usable_minute" for row in attacks),
        "attack_ordering_screen": ordering_screen(attacks),
        "incident_keys_with_positive_loss_counts": {
            code: len(damage_keys[code]) for code in ("P", "L", "N")
        },
        "by_year": audit_years,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    print(json.dumps(build(args.source, args.output), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
