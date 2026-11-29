"""Build documented observation tables for Vietnam, Colombia and Sri Lanka."""

import argparse
from collections import Counter
import csv
from datetime import date, time
import json
from pathlib import Path
import re
import shutil


ROOT = Path(__file__).resolve().parents[1]
SUBDAILY = ROOT / "research/subdaily"
PRIORITY = SUBDAILY / "priority-conflicts"
LEGACY = SUBDAILY / "yemen-colombia"
CNMH = "https://centrodememoriahistorica.gov.co/wp-content/uploads/2020/01/Bojay%C3%A1-La-guera-sin-l%C3%ADmites.pdf"
PILOT_SOURCES = {
    "victims-unit": "https://www.unidadvictimas.gov.co/especiales/Bojaya/index.html",
    "defensoria12": (
        "https://www.defensoria.gov.co/documents/20123/1311006/humanitaria12.pdf/"
        "76b75942-f491-a828-6df4-406a9e15ed00"
    ),
    "cev-mitu": (
        "https://www.comisiondelaverdad.co/sites/default/files/2022-08/Caso%20Toma%20de%20Mitu%CC%81.pdf"
    ),
    "co-ohchr": "https://www.hchr.org.co/wp/wp-content/uploads/2002/05/bojaya.pdf",
}
COLUMNS = [
    "observation_id", "date_as_reported", "date_basis", "case_group", "place_as_reported",
    "actor_as_reported", "observation", "outcome_as_reported", "clock_start", "clock_end",
    "daypart_as_reported", "source_timing_label", "time_role", "order_within_case",
    "comparison_observation_id", "qualification", "source_url", "source_locator",
    "attribution_group",
]


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def row(observation_id, date_text, observation, source_url, **fields):
    date.fromisoformat(date_text)
    values = {column: "" for column in COLUMNS}
    values.update(
        observation_id=observation_id, date_as_reported=date_text,
        date_basis="occurrence", observation=observation, source_url=source_url,
    )
    values.update(fields)
    for key in ("clock_start", "clock_end"):
        if values[key]:
            time.fromisoformat(values[key])
    if "time_role" not in fields:
        values["time_role"] = clock_role(values["source_timing_label"], values)
    return values


def clock_role(label, values):
    if "receipt" in label:
        return "receipt"
    if "communication" in label:
        return "communication"
    if "latest_time" in label or label == "reported_end":
        return "bound_or_end"
    if "relative" in label:
        return "relative_order"
    if values["clock_start"] or values["clock_end"]:
        return "reported_occurrence"
    if values.get("daypart_as_reported") or label in {"daypart", "part_of_day"}:
        return "reported_daypart"
    return "date_only"


def page_reference(page, row_number):
    return f"Result page {page}, table row {row_number}"


def colombia_rows():
    for r in read_csv(PRIORITY / "colombia-cinep-shared-case-actions.csv"):
        yield row(
            r["observation_id"], r["date"], r["observation"], r["source_url"],
            case_group=f"cinep-{r['case_digest']}", place_as_reported=r["location"],
            actor_as_reported=r["reported_actor"], attribution_group=r["attribution"],
            clock_start=r["clock_start"], clock_end=r["clock_end"], daypart_as_reported=r["reported_daypart"],
            source_timing_label=r["precision"], order_within_case=r["sequence"], qualification=r["qualification"],
            source_locator=f"{r['source_locator']} | SHA-256 {r['case_digest']}",
        )
    for r in read_csv(PRIORITY / "colombia-sivel-2002-reviewed-sample.csv"):
        clock = r["occurrence_time_reported"]
        is_daypart = r["precision"] == "daypart"
        yield row(
            f"co-sivel-sample-{r['sample_id']}", r["date"], r["action"], r["source_url"],
            place_as_reported=r["location"], actor_as_reported=r["actor_for_timed_action"],
            clock_start="" if is_daypart else clock, daypart_as_reported=clock if is_daypart else "",
            source_timing_label=r["precision"], qualification=r["qualification"],
            source_locator=page_reference(r["result_page"], r["table_row"]) + f" | SHA-256 {r['source_payload_sha256']}",
        )
    for r in read_csv(PRIORITY / "colombia-sivel-reviewed.csv"):
        yield row(
            f"co-sivel-check-{r['case_page']}-{r['case_row']}", r["date"], r["action"], r["source_url"],
            place_as_reported=r["municipality"], actor_as_reported=r["reported_actor"],
            outcome_as_reported=r["outcome"], clock_start=r["start_or_clock"], clock_end=r["end_clock"],
            daypart_as_reported=r["reported_daypart"], source_timing_label=r["timing_qualification"],
            source_locator=page_reference(r["case_page"], r["case_row"]),
        )
    for r in read_csv(LEGACY / "colombia-reviewed.csv"):
        is_end = r["clock_role"] == "reported_end"
        month = r["date"][5:7]
        issue = 23 + (int(month) - 1) // 3
        yield row(
            r["observation_id"], r["date"], r["event"],
            f"https://www.nocheyniebla.org/wp-content/uploads/u1/{issue}/pdf/noche{month}02.pdf",
            place_as_reported=f"{r['municipality']}, {r['department']}", actor_as_reported=r["reported_actor"],
            clock_start="" if is_end else r["clock_local_reported"],
            clock_end=r["clock_local_reported"] if is_end else "", source_timing_label=r["clock_role"],
            qualification=r["notes"], source_locator=f"{r['source_file']}, PDF p. {r['pdf_page']}",
        )
    for index, r in enumerate(read_csv(LEGACY / "colombia-mmv-public-cases.csv"), 1):
        yield row(
            f"co-mmv-{index:02d}", r["event_date"], r["action"], r["source_url"],
            date_basis=r["date_basis"], case_group=r["case_group"],
            place_as_reported=", ".join(filter(None, (r["site_reported"], r["municipality_reported"], r["department_reported"]))),
            actor_as_reported=r["actor_attributed"],
            clock_start=r["event_clock_local"], order_within_case=r["within_case_order"],
            time_role="relative_order" if r["within_case_order"] else "date_only",
            outcome_as_reported=f"Reported fatalities: {r['fatalities_reported']}" if r["fatalities_reported"] else "",
            qualification=r["mmv_disposition"],
            source_locator=f"Printed p. {r['printed_page']}" if r["printed_page"] else "",
        )
    for index, r in enumerate(read_csv(LEGACY / "colombia-defensoria-caq-events.csv"), 1):
        yield row(
            f"co-defensoria-{index:02d}", r["event_date"], r["action"], r["source_url"],
            case_group=r["related_mmv_case"], place_as_reported=f"{r['site']}, {r['municipality']}",
            actor_as_reported=r["actor_reported"], daypart_as_reported=r["reported_daypart"],
            qualification=r["source_qualification"], source_locator=f"PDF p. {r['pdf_page']}",
        )
    for r in read_csv(ROOT / "research/pilots/colombia-subdaily.csv"):
        yield row(
            r["observation_id"], r["date"], r["observation"], PILOT_SOURCES[r["source_key"]],
            case_group=r["episode"], place_as_reported=r["place"], actor_as_reported=r["actor_reported"],
            clock_start=r["clock_start"], clock_end=r["clock_end"], source_timing_label=r["clock_precision"],
            daypart_as_reported="dawn" if r["observation_id"] == "co-m01" else "",
            source_locator=r["source_locator"],
        )
    dayparts = {"co-c01": "afternoon", "co-c05": "midmorning", "co-c06": "afternoon"}
    for r in read_csv(SUBDAILY / "colombia-bojaya-cnmh.csv"):
        timing = "communication" if r["record_type"] in {"communication", "request"} else r["clock_role"]
        yield row(
            r["observation_id"], r["date"], r["observation"], CNMH,
            case_group="Bojaya", place_as_reported=r["place"], actor_as_reported=r["actor_reported"],
            clock_start=r["clock_start"], clock_end=r["clock_end"], source_timing_label=r["clock_role"],
            daypart_as_reported=dayparts.get(r["observation_id"], ""),
            time_role="communication" if timing == "communication" else clock_role(timing, r),
            source_locator=r["source_locator"], comparison_observation_id=r["prior_pilot_id"],
        )
    for r in read_csv(SUBDAILY / "multilingual-observations.csv"):
        if r["conflict"] != "Colombia":
            continue
        label = r["clock_as_reported"]
        is_clock = bool(re.fullmatch(r"\d{2}:\d{2}", label))
        yield row(
            r["observation_id"], r["date"], r["observation"], PILOT_SOURCES[r["source_key"]],
            case_group="Bojaya", place_as_reported=r["place"], actor_as_reported=r["reported_actor"],
            clock_start=label if is_clock else "", daypart_as_reported="" if is_clock else label,
            source_timing_label=r["clock_role"],
            source_locator=r["source_locator"], comparison_observation_id=r["comparison_id"],
        )


def sri_lanka_rows():
    for index, r in enumerate(read_csv(PRIORITY / "sri-lanka-slmm-reviewed.csv"), 1):
        yield row(
            f"lk-slmm-{index:02d}", r["date"], r["event"], r["source_url"],
            date_basis="record date" if "receipt" in r["clock_role"] or "communication" in r["clock_role"] else "occurrence",
            case_group=r["case_group"], actor_as_reported=r["actor"],
            outcome_as_reported=r["outcome"], clock_start=r["clock_start"], clock_end=r["clock_end"],
            source_timing_label=r["clock_role"], qualification=r["basis"],
        )
    for index, r in enumerate(read_csv(PRIORITY / "sri-lanka-uthr-reviewed.csv"), 1):
        yield row(
            f"lk-uthr-{index:02d}", r["reported_date"], r["reported_action"], r["source_url"],
            place_as_reported=r["place"], actor_as_reported=r["attributed_actor"],
            outcome_as_reported=r["outcome"], clock_start=r["reported_clock"],
            source_timing_label=r["clock_role"], qualification=r["qualification"],
        )


def write_observations(path, items):
    rows = sorted(items, key=lambda item: (item["date_as_reported"], item["observation_id"]))
    ids = {r["observation_id"] for r in rows}
    if len(ids) != len(rows):
        raise ValueError(f"Repeated observation IDs in {path.name}")
    if any(r["comparison_observation_id"] and r["comparison_observation_id"] not in ids for r in rows):
        raise ValueError(f"Unresolved comparison link in {path.name}")
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    return {
        "rows": len(rows),
        "time_roles": dict(Counter(r["time_role"] for r in rows)),
        "linked_source_comparisons": sum(bool(r["comparison_observation_id"]) for r in rows),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vndba_pilot_csv", type=Path)
    parser.add_argument("output_directory", type=Path)
    args = parser.parse_args()
    out = args.output_directory
    out.mkdir(parents=True, exist_ok=True)
    records = read_csv(args.vndba_pilot_csv)
    if len(records) != len({r["master_event_id"] for r in records}):
        raise ValueError("Repeated Vietnam pilot IDs")
    if any(not r["date"].startswith("1969-") or r["archive_series"] != "VNDBA" for r in records):
        raise ValueError("Expected the 1969 VNDBA pilot")
    shutil.copyfile(args.vndba_pilot_csv, out / "vietnam-vndba-1969.csv")
    summary = {
        "vietnam": {
            "rows": len(records),
            "source_component_matches": sum(r["component_link"] == "linked" for r in records),
        },
        "colombia": write_observations(out / "colombia-reviewed-observations.csv", colombia_rows()),
        "sri_lanka": write_observations(out / "sri-lanka-reviewed-observations.csv", sri_lanka_rows()),
    }
    (out / "manifest.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
