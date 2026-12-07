"""Build France's annual retail fuel releases into provenance-linked Parquet tables."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from contextlib import ExitStack
import csv
from hashlib import file_digest
import json
from pathlib import Path
import tempfile
from zipfile import ZipFile

import duckdb
from lxml import etree


YEARS = tuple(range(2007, 2027))
SOURCES = "https://donnees.roulez-eco.fr/opendata/annee"
GRADES = {1: "Gazole", 2: "SP95", 3: "E85", 4: "GPLc", 5: "E10", 6: "SP98"}
COLUMNS = {
    "postings": ("station_id", "station_source_row", "child_ordinal", "fuel_id_raw", "fuel_raw",
                 "clock_raw", "value_raw"),
    "stations": ("station_id", "station_source_row", "latitude_raw", "longitude_raw",
                 "postcode", "road_code", "address", "municipality"),
    "availability": ("station_id", "station_source_row", "child_ordinal", "record_type",
                     "fuel_id_raw", "fuel_raw", "start_raw", "end_raw", "status_raw"),
    "metadata": ("station_id", "station_source_row", "child_ordinal", "record_type", "xml"),
}


def pin(path):
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def quote(value):
    return "'" + str(value).replace("'", "''") + "'"


def atomic_copy(db, select, path):
    intermediate = path.with_suffix(".parquet.part")
    db.execute(f"COPY ({select}) TO {quote(intermediate)} (FORMAT PARQUET, COMPRESSION ZSTD)")
    intermediate.replace(path)


def write_stage(source, stage, year, sha):
    stage.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=f"fuel-{year}-", dir=stage) as work:
        paths = {table: Path(work) / f"{table}.csv" for table in COLUMNS}
        stats = dict.fromkeys(paths, 0)
        with ZipFile(source) as archive, ExitStack() as stack:
            member, = [name for name in archive.namelist() if name.lower().endswith(".xml")]
            stream = stack.enter_context(archive.open(member))
            writers = {
                table: csv.writer(stack.enter_context(path.open("w", encoding="utf-8", newline="")))
                for table, path in paths.items()
            }
            for table, writer in writers.items():
                writer.writerow(COLUMNS[table])
            for ordinal, (_, node) in enumerate(etree.iterparse(stream, tag="pdv"), 1):
                identity = (node.get("id"), ordinal)
                writers["stations"].writerow((
                    *identity, node.get("latitude"), node.get("longitude"), node.get("cp"),
                    node.get("pop"), node.findtext("adresse"), node.findtext("ville"),
                ))
                stats["stations"] += 1
                for child_index, child in enumerate(node, 1):
                    key = (*identity, child_index)
                    get = child.get
                    if child.tag == "prix":
                        writers["postings"].writerow((*key, get("id"), get("nom"), get("maj"), get("valeur")))
                        stats["postings"] += 1
                    elif child.tag in ("rupture", "fermeture"):
                        writers["availability"].writerow((
                            *key, child.tag, get("id"), get("nom"), get("debut"), get("fin"), get("type"),
                        ))
                        stats["availability"] += 1
                    elif child.tag not in ("ville", "adresse"):
                        writers["metadata"].writerow((
                            *key, child.tag, etree.tostring(child, encoding="unicode", with_tail=False),
                        ))
                        stats["metadata"] += 1
                node.clear()
                while node.getprevious() is not None:
                    del node.getparent()[0]

        with duckdb.connect(config={"threads": 1}) as db:
            for table, path in paths.items():
                select = f"""
                    SELECT {year}::SMALLINT AS archive_year,
                           * REPLACE (station_source_row::INTEGER AS station_source_row
                             {', child_ordinal::INTEGER AS child_ordinal' if table != 'stations' else ''})
                    FROM read_csv({quote(path)}, all_varchar=true, header=true, delim=',')
                """
                if table == "postings":
                    select = f"""
                        WITH typed AS (
                            SELECT *, TRY_CAST(clock_raw AS TIMESTAMP) AS local_clock,
                                   TRY_CAST(replace(value_raw, ',', '.') AS DECIMAL(14, 6)) AS raw_numeric
                            FROM ({select})
                        )
                        SELECT * EXCLUDE (raw_numeric),
                               CASE WHEN raw_numeric BETWEEN 0.05 AND 9.999999 THEN raw_numeric
                                    WHEN raw_numeric BETWEEN 100 AND 9999 AND raw_numeric = trunc(raw_numeric)
                                        THEN (raw_numeric / 1000)::DECIMAL(14, 6) END AS eur_per_litre,
                               CASE WHEN raw_numeric BETWEEN 0.05 AND 9.999999 THEN 'euros'
                                    WHEN raw_numeric BETWEEN 100 AND 9999 AND raw_numeric = trunc(raw_numeric)
                                        THEN 'milli-euros' ELSE 'unresolved' END AS unit_convention,
                               TRY_CAST(fuel_id_raw AS SMALLINT) AS fuel_id
                        FROM typed
                    """
                atomic_copy(db, select, stage / f"{table}-{year}.parquet")

    result = {"archive_year": year, "file": source.name, "bytes": source.stat().st_size, "sha256": sha,
              "url": f"{SOURCES}/{year}" if year != YEARS[-1] else SOURCES, "xml": member, **stats}
    state = stage / f"archive-{year}.json"
    intermediate = state.with_suffix(".json.part")
    intermediate.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    intermediate.replace(state)
    return result


def stage_year(job):
    source, stage, year = job
    sha = pin(source)
    marker = stage / f"archive-{year}.json"
    if marker.is_file() and all((stage / f"{table}-{year}.parquet").is_file() for table in COLUMNS):
        cached = json.loads(marker.read_text(encoding="utf-8"))
        if cached["sha256"] == sha:
            return cached
    result = write_stage(source, stage, year, sha)
    print(f"Staged {year}: {result['postings']:,} price records", flush=True)
    return result


def sources(raw, years, stage, workers):
    jobs = [(raw / f"france-fuel-{year}.zip", stage, year) for year in years]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(stage_year, jobs))


def sql_path_list(paths):
    return "[" + ", ".join(quote(p) for p in paths) + "]"


def register(db, stage, years):
    for table in COLUMNS:
        path_array = sql_path_list(stage / f"{table}-{year}.parquet" for year in years)
        db.execute(f"CREATE VIEW {table} AS SELECT * FROM read_parquet({path_array})")


def event_slots(db, year, paths):
    grades = ", ".join(str(code) for code in GRADES)
    db.execute(f"""
        CREATE OR REPLACE TEMP TABLE slots AS
        SELECT station_id, fuel_id, local_clock,
               CASE WHEN count(DISTINCT eur_per_litre) = 1 THEN min(eur_per_litre) END AS posted_eur_per_litre,
               count(*)::INTEGER AS source_postings,
               count(eur_per_litre)::INTEGER AS normalized_source_postings,
               count(DISTINCT eur_per_litre)::INTEGER AS unique_prices
        FROM read_parquet({sql_path_list(paths)})
        WHERE local_clock >= TIMESTAMP '{year}-01-01' AND local_clock < TIMESTAMP '{year + 1}-01-01'
          AND station_id IS NOT NULL AND fuel_id IN ({grades})
        GROUP BY station_id, fuel_id, local_clock
    """)


def build_events(db, output, year, paths):
    event_slots(db, year, paths)
    db.execute("""
        CREATE OR REPLACE TEMP TABLE current_ledger AS
        WITH sequence AS (
            SELECT * FROM slots
            UNION ALL
            SELECT p.* FROM previous p
            SEMI JOIN (SELECT DISTINCT station_id, fuel_id FROM slots) s USING (station_id, fuel_id)
        ), lagged AS (
            SELECT *,
                   lag(local_clock) OVER history AS previous_clock,
                   lag(posted_eur_per_litre) OVER history AS previous_eur_per_litre
            FROM sequence
            WINDOW history AS (PARTITION BY station_id, fuel_id ORDER BY local_clock)
        )
        SELECT *,
               CASE WHEN unique_prices = 0 THEN 'unresolved_price'
                    WHEN unique_prices > 1 THEN 'conflicting_price'
                    WHEN previous_eur_per_litre IS NULL THEN 'unanchored'
                    WHEN previous_eur_per_litre = posted_eur_per_litre THEN 'unchanged'
                    ELSE 'changed' END AS posting_status,
               posted_eur_per_litre - previous_eur_per_litre AS change_eur_per_litre,
               date_diff('second', previous_clock, local_clock) AS seconds_since_previous
        FROM lagged
        WHERE local_clock >= (SELECT min(local_clock) FROM slots)
    """)
    db.execute("""
        CREATE OR REPLACE TEMP TABLE previous AS
        SELECT * FROM (
            SELECT * FROM previous
            ANTI JOIN (SELECT DISTINCT station_id, fuel_id FROM slots) s USING (station_id, fuel_id)
            UNION ALL
            SELECT * FROM slots
            QUALIFY row_number() OVER (PARTITION BY station_id, fuel_id ORDER BY local_clock DESC) = 1
        )
    """)

    ledger_path = output / f"price-ledger-{year}.parquet"
    batch_path = output / f"station-price-batches-{year}.parquet"
    atomic_copy(db, "SELECT * FROM current_ledger ORDER BY station_id, local_clock, fuel_id", ledger_path)
    grade_fields = ",\n".join(
        f"max(change_eur_per_litre) FILTER (WHERE fuel_id = {code}) AS {grade.lower()}_delta"
        for code, grade in GRADES.items()
    )
    atomic_copy(db, f"""
        SELECT station_id, local_clock, count(*)::INTEGER AS changed_grades, {grade_fields},
               max(seconds_since_previous) AS longest_prior_grading_gap_seconds
        FROM current_ledger
        WHERE posting_status = 'changed'
        GROUP BY station_id, local_clock
        ORDER BY station_id, local_clock
    """, batch_path)
    posts = dict(db.execute("SELECT posting_status, count(*) FROM current_ledger GROUP BY 1").fetchall())
    batches = db.execute(f"""
        SELECT count(*), count(*) FILTER (WHERE changed_grades > 1)
        FROM read_parquet({quote(batch_path)})
    """).fetchone()
    dates = db.execute("SELECT min(local_clock)::VARCHAR, max(local_clock)::VARCHAR FROM current_ledger").fetchone()
    print(f"Built {year}: {sum(posts.values()):,} price slots, {batches[0]:,} price-change batches", flush=True)
    return {
        "event_year": year, "earliest_clock": dates[0], "latest_clock": dates[1],
        "postings_by_status": dict(sorted(posts.items())), "changed_batches": batches[0],
        "multigrade_changed_batches": batches[1],
    }


def build_availability(db, output):
    path = output / "availability.parquet"
    atomic_copy(db, """
        WITH typed AS (
            SELECT *, TRY_CAST(fuel_id_raw AS SMALLINT) AS fuel_id,
                TRY_CAST(start_raw AS TIMESTAMP) AS start_clock,
                TRY_CAST(end_raw AS TIMESTAMP) AS end_clock
            FROM availability
        )
        SELECT *,
            CASE WHEN start_clock IS NULL THEN 'start_unresolved'
                 WHEN end_raw IS NULL THEN 'open_end'
                 WHEN end_clock IS NULL OR end_clock < start_clock THEN 'end_unresolved'
                 ELSE 'closed_interval' END AS interval_status
        FROM typed
        ORDER BY station_id, archive_year, station_source_row, child_ordinal
    """, path)
    return [
        {"record_type": kind, "interval_status": flag, "rows": count}
        for kind, flag, count in db.execute(f"""
            SELECT record_type, interval_status, count(*)
            FROM read_parquet({quote(path)})
            GROUP BY 1, 2 ORDER BY 1, 2
        """).fetchall()
    ]


def build_history(output, stage, years, manifest):
    normalized = output / "normalized"
    normalized.mkdir(exist_ok=True)
    with duckdb.connect(config={"threads": 4, "memory_limit": "2GB",
                                "temp_directory": str(output / "duckdb-spill")}) as db:
        register(db, stage, years)
        file_bounds = db.execute("""
            SELECT archive_year, year(min(local_clock)), year(max(local_clock)),
                   count(*) FILTER (WHERE local_clock IS NULL),
                   count(*) FILTER (WHERE eur_per_litre IS NULL),
                   count(*) FILTER (WHERE fuel_id IS NULL OR fuel_id NOT BETWEEN 1 AND 6 OR station_id IS NULL)
            FROM postings GROUP BY archive_year ORDER BY archive_year
        """).fetchall()
        db.execute("""
            CREATE TEMP TABLE previous (
                station_id VARCHAR, fuel_id SMALLINT, local_clock TIMESTAMP,
                posted_eur_per_litre DECIMAL(14, 6), source_postings INTEGER,
                normalized_source_postings INTEGER, unique_prices INTEGER
            )
        """)
        history = []
        for year in years:
            paths = [stage / f"postings-{file_year}.parquet"
                     for file_year, low, high, *_ in file_bounds if low is not None and low <= year <= high]
            if paths:
                history.append(build_events(db, normalized, year, paths))
        availability = build_availability(db, normalized)
        bounds = {
            year: {"first_clock_year": low, "last_clock_year": high, "invalid_or_missing_clocks": clock,
                   "unresolved_units_or_values": value, "unresolved_station_or_grade": identity}
            for year, low, high, clock, value, identity in file_bounds
        }
    return {"sources": [{**entry, **bounds[entry["archive_year"]]} for entry in manifest],
            "event_years": history, "availability": availability}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--first-year", type=int, default=YEARS[0])
    parser.add_argument("--last-year", type=int, default=YEARS[-1])
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--stage-only", action="store_true")
    args = parser.parse_args()
    years = tuple(range(args.first_year, args.last_year + 1))
    if not years or any(year not in YEARS for year in years):
        raise ValueError("Use a nonempty span within the published archive years")
    args.output.mkdir(parents=True, exist_ok=True)
    stage = args.output / "source-tables"
    manifest = sources(args.raw, years, stage, args.workers)
    if not args.stage_only:
        result = build_history(args.output, stage, years, manifest)
        (args.output / "audit.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
