"""Apply the French fuel pilot's geographic and timing screens to every archive month."""

import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
import csv
from datetime import datetime
import gzip
from io import TextIOWrapper
import json
from pathlib import Path

import duckdb

from pilot_france_fuel import DAY, dyads_from_coverage, neighbour_screen, rates, station_turns


GRADES = {1: "Gazole", 5: "E10"}


def write_rows(path, rows):
    if not rows:
        return
    # Fix gzip metadata so another run produces byte-identical output.
    temporary = path.with_suffix(".gz.part")
    with temporary.open("wb") as backing:
        with gzip.GzipFile(filename="", fileobj=backing, mode="wb", mtime=0) as stream:
            with TextIOWrapper(stream, encoding="utf-8", newline="") as text:
                writer = csv.DictWriter(text, fieldnames=list(rows[0]), lineterminator="\n")
                writer.writeheader()
                writer.writerows(rows)
    temporary.replace(path)


def month_end(year, month):
    return datetime(year + 1, 1, 1) if month == 12 else datetime(year, month + 1, 1)


def screen_year(job):
    root, destination, year, available_until = job
    station_path = root / "source-tables" / f"stations-{year}.parquet"
    ledger_path = root / "normalized" / f"price-ledger-{year}.parquet"
    rollup = {}
    tables = defaultdict(list)
    with duckdb.connect(config={"threads": 1}) as db:
        stations = {
            station: (lat, lon, postcode) for station, lat, lon, postcode in db.execute("""
                WITH clean AS (
                    SELECT station_id, try_cast(latitude_raw AS DOUBLE) / 100000 AS lat,
                           try_cast(longitude_raw AS DOUBLE) / 100000 AS lon, postcode
                    FROM read_parquet(?)
                )
                SELECT station_id, min(lat), min(lon), min(postcode) FROM clean
                WHERE station_id IS NOT NULL AND lat BETWEEN 41 AND 52 AND lon BETWEEN -6 AND 10
                GROUP BY station_id HAVING count(DISTINCT (lat, lon, postcode)) = 1
            """, [str(station_path)]).fetchall()
        }
        db.read_parquet(str(ledger_path)).create_view("ledger")
        coverage = defaultdict(dict)
        for month, station, fuel, days in db.execute("""
            SELECT month(local_clock), station_id, fuel_id, count(DISTINCT CAST(local_clock AS DATE))
            FROM ledger
            WHERE posted_eur_per_litre IS NOT NULL
            GROUP BY 1, 2, 3
        """).fetchall():
            coverage[month][station, GRADES.get(fuel, str(fuel))] = days
        for month, counts in sorted(coverage.items()):
            key = f"{year}-{month:02d}"
            pairs = dyads_from_coverage(stations, counts)
            if not pairs:
                rollup[key] = {"pairs": 0}
                continue
            station_ids = [p[k] for p in pairs for k in ("station_a", "station_b")]
            focal = defaultdict(dict)
            for station, stamp, grade, change in db.execute("""
                SELECT station_id, local_clock, fuel_id, change_eur_per_litre
                FROM ledger
                WHERE month(local_clock) = ? AND station_id IN (SELECT unnest(?))
                  AND fuel_id IN (1, 5) AND posting_status = 'changed'
            """, [month, station_ids]).fetchall():
                focal[station].setdefault(stamp, {})[GRADES[grade]] = change
            turns, links, ties = station_turns(pairs, focal, DAY)
            screen = neighbour_screen(pairs, focal, end=min(month_end(year, month), available_until))
            untied = [r for r in screen if not r["same_timestamp"]]
            comparable = [r for r in untied if r["placebo_7d_eligible"] and not r["placebo_same_timestamp"]]
            rollup[key] = {
                "pairs": len(pairs), "station_turns": len(turns), "same_clock_pair_times": ties,
                "untied_triggers": len(untied), "untied_trigger_followups": rates(untied, "minutes_to_next_neighbour_batch"),
                "calendar_comparison_triggers": len(comparable),
                "calendar_actual": rates(comparable, "minutes_to_next_neighbour_batch"),
                "calendar_shift": rates(comparable, "placebo_minutes_to_next_batch"),
            }
            for name, rows in (("pairs", pairs), ("turns", turns), ("turn-links", links), ("neighbour-sequences", screen)):
                tables[name].extend({"month": key, **row} for row in rows)
    for name, rows in tables.items():
        write_rows(destination / f"{name}-{year}.csv.gz", rows)
    print(f"Screened {year}: {sum(v.get('station_turns', 0) for v in rollup.values()):,} turns", flush=True)
    return rollup


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("history", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--workers", default=3, type=int)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    audit = json.loads((args.history / "audit.json").read_text())
    available_until = datetime.fromisoformat(max(obj["latest_clock"] for obj in audit["event_years"]
                                                   if obj["latest_clock"] is not None))
    jobs = [(args.history, args.output, obj["event_year"], available_until) for obj in audit["event_years"]]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        months = {k: v for year in pool.map(screen_year, jobs) for k, v in year.items()}
    (args.output / "audit.json").write_text(json.dumps(months, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
