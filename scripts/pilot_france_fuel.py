"""Build and screen the January 2024 French fuel price pilot."""

import argparse
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
import csv
from datetime import datetime, timedelta
from decimal import Decimal, InvalidOperation
from hashlib import file_digest
from itertools import product
import json
from math import asin, cos, radians, sin, sqrt
from pathlib import Path
from xml.etree.ElementTree import iterparse
from zipfile import ZipFile


START = datetime(2024, 1, 1)
END = datetime(2024, 2, 1)
PRIOR = datetime(2023, 12, 1)
FOCAL = ("Gazole", "E10")
WINDOWS = (30, 120, 360, 1440)
DAY = timedelta(days=1)


def parse_clock(value):
    try:
        clock = datetime.fromisoformat(value)
    except (ValueError, TypeError):
        return None
    if clock.tzinfo is not None or len(value) < 16:
        return None
    return clock


def read_archive(path, prices, stations, stockouts, counts, label):
    with ZipFile(path) as archive:
        xml, = [name for name in archive.namelist() if name.lower().endswith(".xml")]
        with archive.open(xml) as source:
            nodes = iterparse(source, events=("start", "end"))
            _, root = next(nodes)
            for event, node in nodes:
                if event == "start" and node.tag == "pdv":
                    station = node.get("id")
                    if station and node.get("latitude") and node.get("longitude"):
                        try:
                            lat = float(node.get("latitude")) / 100_000
                            lon = float(node.get("longitude")) / 100_000
                        except ValueError:
                            counts[f"{label}_invalid_coordinates"] += 1
                            continue
                        if 41 <= lat <= 52 and -6 <= lon <= 10:
                            stations[station] = (lat, lon, node.get("cp", ""))
                    continue
                if event != "end":
                    continue
                if node.tag == "prix":
                    clock = parse_clock(node.get("maj"))
                    if clock is None:
                        counts[f"{label}_unusable_source_price_clocks"] += 1
                    elif PRIOR <= clock < END:
                        scope = "january" if clock >= START else "december"
                        counts[f"{scope}_source_price_rows"] += 1
                        try:
                            price = Decimal(node.get("valeur"))
                            if not price.is_finite() or price <= 0:
                                raise InvalidOperation
                        except (InvalidOperation, TypeError):
                            counts[f"{scope}_invalid_price_rows"] += 1
                        else:
                            prices[station, node.get("nom")][clock].add(price)
                elif node.tag == "rupture" and node.get("debut"):
                    onset = parse_clock(node.get("debut"))
                    raw_end = node.get("fin")
                    end = parse_clock(raw_end)
                    if onset is None or (raw_end and end is None) or (end and end < onset):
                        counts[f"{label}_invalid_stockout_intervals"] += 1
                    elif onset < END and (end is None or end > START):
                        stockouts.add((station, node.get("nom"), onset, end, node.get("type", "")))
                elif node.tag == "pdv":
                    root.remove(node)
                node.clear()


def timestamp(clock):
    return clock.isoformat(timespec="seconds") if clock is not None else ""


def price_changes(prices, counts):
    rows = []
    post_days = defaultdict(set)
    for (station, grade), dates in sorted(prices.items()):
        previous = None
        previous_clock = None
        for clock, values in sorted(dates.items()):
            if len(values) != 1:
                if clock >= START:
                    counts["january_conflicting_station_fuel_clocks"] += 1
                previous = previous_clock = None
                continue
            price, = values
            if clock >= START:
                post_days[station, grade].add(clock.date())
                if previous is None:
                    counts["january_first_or_unanchored_prices"] += 1
                elif price == previous:
                    counts["january_unchanged_posts"] += 1
                else:
                    counts["january_price_changes"] += 1
                    rows.append({
                        "station_id": station, "fuel": grade, "timestamp": timestamp(clock),
                        "previous_timestamp": timestamp(previous_clock), "previous_eur_per_litre": previous,
                        "new_eur_per_litre": price, "change_eur_per_litre": price - previous,
                    })
            previous, previous_clock = price, clock
    return rows, post_days


def combine(changes):
    grouped = defaultdict(dict)
    for row in changes:
        grouped[row["station_id"], row["timestamp"]][row["fuel"]] = row["change_eur_per_litre"]
    return grouped


def distance(left, right):
    lat1, lon1 = map(radians, left[:2])
    lat2, lon2 = map(radians, right[:2])
    x = sin((lat2 - lat1) / 2) ** 2 + cos(lat1) * cos(lat2) * sin((lon2 - lon1) / 2) ** 2
    return 6371.0088 * 2 * asin(sqrt(x))


def dyads(stations, post_days):
    return dyads_from_coverage(stations, {key: len(days) for key, days in post_days.items()})


def dyads_from_coverage(stations, posted_day_counts):
    active = {station for station, _ in posted_day_counts} & stations.keys()
    buckets = defaultdict(list)
    closest = {}
    for station in sorted(active):
        lat, lon, _ = stations[station]
        buckets[int((lat + 90) * 10), int((lon + 180) * 10)].append(station)
    for station in sorted(active):
        info = stations[station]
        lat, lon, _ = info
        x, y = int((lat + 90) * 10), int((lon + 180) * 10)
        neighbours = []
        for dx, dy in product(range(-1, 2), repeat=2):
            for other in buckets[x + dx, y + dy]:
                if station != other:
                    km = distance(info, stations[other])
                    if km <= 5:
                        neighbours.append((km, other))
        closest[station] = sorted(neighbours)[:2]
    pairs = []
    for station, neighbours in closest.items():
        if not neighbours:
            continue
        km, other = neighbours[0]
        if station >= other or not 0.3 <= km <= 3:
            continue
        if closest[other][0][1] != station:
            continue
        if any(len(closest[s]) > 1 and closest[s][1][0] < km + 1 for s in (station, other)):
            continue
        if any(posted_day_counts.get((s, grade), 0) < 10 for s, grade in product((station, other), FOCAL)):
            continue
        pairs.append({
            "pair_id": len(pairs) + 1, "station_a": station, "station_b": other,
            "distance_km": round(km, 4), "postcode_a": stations[station][2], "postcode_b": stations[other][2],
            **{f"{side}_{grade}_posted_days": posted_day_counts[id_, grade]
               for side, id_ in (("a", station), ("b", other)) for grade in FOCAL},
        })
    return pairs


def next_change(at, times):
    index = bisect_right(times, at)
    minutes = (times[index] - at).total_seconds() / 60 if index < len(times) else None
    tie = bisect_left(times, at) != index
    return minutes, tie


def focal_batches(grouped):
    focal = defaultdict(dict)
    for (station, clock), changes in grouped.items():
        focus = {fuel: changes[fuel] for fuel in FOCAL if fuel in changes}
        if focus:
            focal[station][datetime.fromisoformat(clock)] = focus
    return focal


def neighbour_screen(pairs, focal, *, end=END):
    output = []
    for pair in pairs:
        for station, other in ((pair["station_a"], pair["station_b"]), (pair["station_b"], pair["station_a"])):
            targets = sorted(focal[other])
            for at, changes in sorted(focal[station].items()):
                if at >= end - DAY:
                    continue
                minutes, tied = next_change(at, targets)
                placebo_at = at + 7 * DAY
                placebo_minutes, placebo_tied = (None, None)
                if placebo_at < end - DAY:
                    placebo_minutes, placebo_tied = next_change(placebo_at, targets)
                outcome = {}
                if minutes is not None and minutes <= 1440:
                    later = at + timedelta(minutes=minutes)
                    outcome = focal[other][later]
                output.append({
                    "pair_id": pair["pair_id"], "station_id": station, "neighbour_id": other,
                    "timestamp": timestamp(at), "diesel_delta": changes.get("Gazole", ""),
                    "e10_delta": changes.get("E10", ""), "same_timestamp": tied,
                    "minutes_to_next_neighbour_batch": minutes,
                    "neighbour_diesel_delta_24h": outcome.get("Gazole", ""),
                    "neighbour_e10_delta_24h": outcome.get("E10", ""),
                    "placebo_7d_eligible": placebo_tied is not None,
                    "placebo_same_timestamp": placebo_tied, "placebo_minutes_to_next_batch": placebo_minutes,
                })
    return output


def station_turns(pairs, focal, maximum_gap):
    turns, links = [], []
    ties = 0
    for pair in pairs:
        a, b = pair["station_a"], pair["station_b"]
        current = None
        for at in sorted(focal[a].keys() | focal[b].keys()):
            if at in focal[a] and at in focal[b]:
                ties += 1
                current = None
                continue
            station = a if at in focal[a] else b
            changes = focal[station][at]
            if (current is None or current["station_id"] != station
                    or at - datetime.fromisoformat(current["end_timestamp"]) > maximum_gap):
                current = {
                    "turn_id": len(turns) + 1, "pair_id": pair["pair_id"], "station_id": station,
                    "start_timestamp": timestamp(at), "end_timestamp": timestamp(at), "batches": 0,
                    "diesel_change_batches": 0, "e10_change_batches": 0,
                    "diesel_net_delta": Decimal(0), "e10_net_delta": Decimal(0),
                }
                turns.append(current)
            current["end_timestamp"] = timestamp(at)
            current["batches"] += 1
            for grade, key in (("Gazole", "diesel"), ("E10", "e10")):
                if grade in changes:
                    current[f"{key}_change_batches"] += 1
                    current[f"{key}_net_delta"] += changes[grade]
            links.append({
                "turn_id": current["turn_id"], "pair_id": pair["pair_id"],
                "station_id": station, "timestamp": timestamp(at),
            })
    return turns, links, ties


def rates(rows, field):
    return {str(minutes): sum(row[field] is not None and row[field] <= minutes for row in rows)
            for minutes in WINDOWS}


def brand_screen(reference, pairs, stations, controls):
    labels = defaultdict(set)
    with reference.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            station = row["id_station_officiel"]
            if station not in stations:
                continue
            label = " ".join(row["nom_normalise"].strip().casefold().split())
            if not label:
                continue
            try:
                coordinates = (float(row["latitude_osm"]), float(row["longitude_osm"]))
            except ValueError:
                continue
            if distance(stations[station], coordinates) <= 0.25:
                labels[station].add(label)

    classifications = {}
    for pair in pairs:
        left, right = labels[pair["station_a"]], labels[pair["station_b"]]
        if len(left) != 1 or len(right) != 1:
            kind = "one_or_both_labels_unresolved"
        else:
            kind = "same_reference_label" if left == right else "different_reference_labels"
        classifications[pair["pair_id"]] = kind
    aggregates = {}
    for kind, count in sorted(Counter(classifications.values()).items()):
        sample = [row for row in controls if classifications[row["pair_id"]] == kind]
        aggregates[kind] = {
            "pairs": count, "matched_triggers": len(sample),
            "actual_followups": rates(sample, "minutes_to_next_neighbour_batch"),
            "seven_day_shift_followups": rates(sample, "placebo_minutes_to_next_batch"),
        }
    with reference.open("rb") as stream:
        return {"reference_sha256": file_digest(stream, "sha256").hexdigest(),
                "by_reference_label_comparison": aggregates}


def write_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def build(prior_archive, pilot_archive, output, brand_reference=None):
    prices = defaultdict(lambda: defaultdict(set))
    stations, stockouts, counts = {}, set(), Counter()
    read_archive(prior_archive, prices, {}, set(), counts, "2023_archive")
    read_archive(pilot_archive, prices, stations, stockouts, counts, "2024_archive")
    changes, post_days = price_changes(prices, counts)
    grouped = combine(changes)
    pairs = dyads(stations, post_days)
    focal = focal_batches(grouped)
    sequences = neighbour_screen(pairs, focal)
    turns, turn_links, turn_ties = station_turns(pairs, focal, DAY)
    positions = {
        field: {pair[field] for pair in pairs} for field in ("station_a", "station_b")
    }
    pair_ids = positions["station_a"] | positions["station_b"]
    batches = [
        {"station_id": station, "timestamp": clock,
         "diesel_delta": fuels.get("Gazole", ""), "e10_delta": fuels.get("E10", ""),
         "changed_grade_count": len(fuels)}
        for (station, clock), fuels in sorted(grouped.items()) if station in pair_ids
    ]
    outages = [
        {"station_id": station, "fuel": fuel, "start": timestamp(start),
         "end": timestamp(end), "source_type": kind}
        for station, fuel, start, end, kind in sorted(stockouts, key=lambda x: (x[0], x[1], x[2], timestamp(x[3]), x[4]))
        if station in pair_ids
    ]
    actual = [row for row in sequences if not row["same_timestamp"]]
    controls = [row for row in actual if row["placebo_7d_eligible"] and not row["placebo_same_timestamp"]]
    two_hour = [row for row in actual
                if row["minutes_to_next_neighbour_batch"] is not None and row["minutes_to_next_neighbour_batch"] <= 120]
    cross = [row for row in two_hour if (
        (row["diesel_delta"] != "" and row["e10_delta"] == "" and row["neighbour_e10_delta_24h"] != "")
        or (row["e10_delta"] != "" and row["diesel_delta"] == "" and row["neighbour_diesel_delta_24h"] != "")
    )]
    single_grade_cuts = {}
    for grade, other in (("diesel", "e10"), ("e10", "diesel")):
        cuts = [
            row for row in actual if row[f"{grade}_delta"] != "" and row[f"{grade}_delta"] < 0
            and row[f"{other}_delta"] == ""
        ]
        followed = [
            row for row in cuts if row["minutes_to_next_neighbour_batch"] is not None
            and row["minutes_to_next_neighbour_batch"] <= 120
        ]
        other_changes = [
            row[f"neighbour_{other}_delta_24h"] for row in followed if row[f"neighbour_{other}_delta_24h"] != ""
        ]
        single_grade_cuts[grade] = {
            "single_focal_grade_cut_triggers": len(cuts), "neighbour_followup_in_two_hours": len(followed),
            "other_grade_changed_in_first_followup": len(other_changes),
            "other_grade_cut_in_first_followup": sum(change < 0 for change in other_changes),
        }
    output.mkdir(parents=True, exist_ok=True)
    write_csv(output / "station-pairs.csv", pairs)
    write_csv(output / "pilot-price-changes.csv", [row for row in changes if row["station_id"] in pair_ids])
    write_csv(output / "pilot-station-batches.csv", batches)
    write_csv(output / "pilot-stockouts.csv", outages)
    write_csv(output / "pilot-neighbour-sequences.csv", sequences)
    write_csv(output / "pilot-station-turns.csv", turns)
    write_csv(output / "pilot-station-turn-links.csv", turn_links)
    with prior_archive.open("rb") as older, pilot_archive.open("rb") as newer:
        audit = {
            "2023_archive_sha256": file_digest(older, "sha256").hexdigest(),
            "2024_archive_sha256": file_digest(newer, "sha256").hexdigest(),
            "input_rows_and_dispositions": dict(sorted(counts.items())),
            "reported_january_station_fuel_clocks": sum(
                sum(clock >= START for clock in series) for series in prices.values()
            ),
            "stations_with_january_price_posts": len({station for station, _ in post_days}),
            "national_station_time_batches_with_price_change": len(grouped),
            "national_multigrade_change_batches": sum(len(codes) > 1 for codes in grouped.values()),
            "national_price_changes_by_grade": dict(sorted(Counter(row["fuel"] for row in changes).items())),
            "national_price_changes_at_least_0_25_eur_in_magnitude": sum(
                abs(row["change_eur_per_litre"]) >= Decimal("0.25") for row in changes
            ),
            "national_stockout_intervals_overlapping_month": len(stockouts),
            "pilot_pairs": len(pairs), "pilot_station_batches_all_grades": len(batches),
            "pilot_price_change_rows_all_grades": sum(row["changed_grade_count"] for row in batches),
            "pilot_stockouts_all_grades": len(outages),
            "pilot_whole_month_focal_grade_batches": len(turn_links) + 2 * turn_ties,
            "pilot_whole_month_same_second_pair_clocks": turn_ties,
            "pilot_provisional_station_turns": len(turns),
            "pilot_turns_by_pair_position": {
                key: sum(row["station_id"] in station_ids for row in turns)
                for key, station_ids in positions.items()
            },
            "pilot_turns_changing_both_focal_grades": sum(
                row["diesel_change_batches"] > 0 and row["e10_change_batches"] > 0 for row in turns
            ),
            "pilot_two_focal_grade_trigger_batches": len(sequences),
            "pilot_same_second_between_neighbours": len(sequences) - len(actual),
            "pilot_untied_trigger_batches": len(actual),
            "pilot_trigger_batches_with_next_neighbour_by_minutes": rates(actual, "minutes_to_next_neighbour_batch"),
            "two_hour_one_grade_trigger_with_other_grade_at_next_neighbour_batch": len(cross),
            "single_grade_cut_diagnostics": single_grade_cuts,
            "matched_placebo_untied_trigger_batches": len(controls),
            "matched_actual_followups": rates(controls, "minutes_to_next_neighbour_batch"),
            "matched_seven_day_shift_followups": rates(controls, "placebo_minutes_to_next_batch"),
        }
    if brand_reference is not None:
        audit["later_station_label_screen"] = brand_screen(brand_reference, pairs, stations, controls)
    (output / "audit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prior_archive", type=Path)
    parser.add_argument("pilot_archive", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--brand-reference", type=Path)
    args = parser.parse_args()
    build(args.prior_archive, args.pilot_archive, args.output, args.brand_reference)


if __name__ == "__main__":
    main()
