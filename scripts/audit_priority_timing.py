"""Screen Vietnam's two-sided records and CINEP's 2002 case timing."""

import argparse
import hashlib
import json
from pathlib import Path
import re

import pandas as pd

from index_cinep_cases import CLOCK, FILES, index_pdf


DAYPART = re.compile(
    CLOCK.pattern
    + r"|\b(?:en|durante|por)\s+(?:horas\s+de\s+)?(?:la\s+)?(?:madrugada|mañana|tarde|noche)\b"
    + r"|\b(?:al\s+)?(?:amanecer|mediod[ií]a|atardecer|anochecer|medianoche)\b"
    + r"|\b(?:[01]?\d|2[0-3])\s*(?:h(?:oras)?\b|[ap]\s*\.?\s*m\.?(?!\w))",
    re.I,
)
SIDES = ["Enemy", "Friendly"]


def vietnam_clock_overlap(path):
    columns = ["incident_id", "date", "archive_series", "event_time", "place", "actor_reported", "event_type"]
    frame = pd.read_csv(path, usecols=columns, dtype=str)
    if not frame["incident_id"].is_unique:
        raise ValueError("Vietnam table has nonunique incident IDs")
    rows = frame.loc[
        frame["date"].between("1963-01-01", "1972-12-31")
        & frame["event_time"].notna()
        & frame["place"].notna()
        & ~frame["event_type"].eq("Large Unit Operation, Friendly")
    ]
    partition = ["archive_series", "place", "date"]
    # Determine ties before dropping unknown sides, so they cannot disappear from the screen.
    untied = rows.loc[~rows.duplicated(partition + ["event_time"], keep=False)]
    known = untied.loc[untied["actor_reported"].isin(SIDES)]
    two_sided = known.groupby(partition)["actor_reported"].transform("nunique").eq(2)
    return known.loc[two_sided].assign(year=lambda table: table["date"].str[:4])


def vietnam(path):
    overlap = vietnam_clock_overlap(path)
    partition = ["archive_series", "place", "date"]
    grouped = overlap.groupby(["year", "archive_series", "actor_reported"]).size().unstack(fill_value=0)
    return {
        "timed_rows_in_two_sided_source_province_days": len(overlap),
        "two_sided_source_province_days": len(overlap[partition].drop_duplicates()),
        "by_year_and_source": grouped.reset_index().to_dict(orient="records"),
    }


def colombia(directory):
    months = {}
    for month, filename in FILES.items():
        rows, audit = index_pdf(directory / filename, month, time_pattern=DAYPART)
        months[month] = {
            "case_fragments": len(rows),
            "fragments_with_time_like_text": audit["case_fragments_with_clock_like_text"],
            "time_like_expressions": audit["clock_like_expressions"],
            "source_pdf_sha256": audit["sha256"],
        }
    return {
        "case_fragments": sum(month["case_fragments"] for month in months.values()),
        "fragments_with_time_like_text": sum(month["fragments_with_time_like_text"] for month in months.values()),
        "time_like_expressions": sum(month["time_like_expressions"] for month in months.values()),
        "months": months,
    }


def sivel(directory):
    from lxml import html

    pages = sorted(directory.glob("page-*.html"))
    if not pages:
        raise ValueError("No saved SIVeL result pages found")
    audit_rows = []
    fingerprints = set()
    flags = 0
    for number, path in enumerate(pages, 1):
        raw = path.read_bytes()
        document = html.fromstring(raw)
        current = document.xpath('//em[@aria-current="page"]/text()')
        next_link = document.xpath('//a[@rel="next"]')
        if current != [str(number)] or bool(next_link) != (number < len(pages)):
            raise ValueError(f"Missing or out-of-order result page at {path}")
        rows = document.xpath("//tbody/tr")
        if not rows:
            raise ValueError(f"No case rows on {path}")
        for row in rows:
            fields = tuple(" ".join(cell.text_content().split()) for cell in row.xpath("./td"))
            if len(fields) != 6 or not fields[0].startswith("2002-01-"):
                raise ValueError(f"Unexpected case table layout or date on {path}")
            fingerprints.add(fields[:5])
            flags += bool(DAYPART.search(fields[4]))
        audit_rows.append({"page": number, "rows": len(rows), "sha256": hashlib.sha256(raw).hexdigest()})
    return {
        "result_pages": len(pages),
        "case_rows": sum(page["rows"] for page in audit_rows),
        "distinct_export_payloads": len(fingerprints),
        "rows_with_time_like_text": flags,
        "pages": audit_rows,
    }


def vndba_completion(pilot_path, pairs_path):
    pilot = pd.read_csv(pilot_path, dtype=str).set_index("master_event_id", verify_integrity=True)
    start = pd.to_datetime(pilot["date"] + " " + pilot["event_time"], format="%Y-%m-%d %H:%M:%S")
    end = pd.to_datetime(
        pilot["completion_date"] + " " + pilot["completion_time"],
        errors="coerce", format="%Y-%m-%d %H:%M",
    )
    pairs = pd.read_csv(pairs_path, dtype=str)
    pairs = pairs.loc[pairs["data_file_origin"].eq("VNDBA") & pairs["date"].str.startswith("1969-")]
    first = pairs["master_event_id"]
    last = pairs["next_master_event_id"]
    first_start = first.map(start)
    first_end = first.map(end)
    last_start = last.map(start)
    usable = first_end.ge(first_start) & last_start.notna()
    gap = (last_start - first_end).where(usable)
    return {
        "pilot_rows": len(pilot),
        "usable_completion_fields": int(end.ge(start).sum()),
        "same_start_and_completion": int(end.eq(start).sum()),
        "completion_strictly_after_start": int(end.gt(start).sum()),
        "candidate_pairs": len(pairs),
        "earlier_completion_available": int(usable.sum()),
        "second_start_after_first_completion": int(gap.gt(pd.Timedelta(0)).sum()),
        "second_start_tied_with_first_completion": int(gap.eq(pd.Timedelta(0)).sum()),
        "second_start_before_first_completion": int(gap.lt(pd.Timedelta(0)).sum()),
        "strictly_ordered_pairs_with_positive_first_duration": int(
            (gap.gt(pd.Timedelta(0)) & first_end.gt(first_start)).sum()
        ),
    }


def sivel_party_candidates(path):
    state_labels = {
        "Armada", "CTI", "DAS", "Ejército", "Estado Colombiano", "Fiscalía",
        "Fuerza Aerea", "Fuerza Pública", "Fuerzas Militares", "GAULA", "INPEC", "Policía", "SIJIN",
    }
    records = pd.read_csv(path, dtype=str)
    flags = records.loc[records["time_language_matches"].astype(int).gt(0)]
    parties = flags["party_as_listed"].fillna("").map(
        lambda value: {label.strip() for label in value.split(",") if label.strip()}
    )
    return {
        "case_rows": len(records),
        "records_with_time_like_text": len(flags),
        "state_label_present": int(parties.map(lambda labels: bool(labels & state_labels)).sum()),
        "state_labels_only": int(parties.map(lambda labels: bool(labels) and labels <= state_labels).sum()),
        "farc_ep_label_present": int(parties.map(lambda labels: "FARC-EP" in labels).sum()),
        "farc_ep_label_only": int(parties.map(lambda labels: labels == {"FARC-EP"}).sum()),
        "both_state_and_farc_ep_labels_present": int(
            parties.map(lambda labels: "FARC-EP" in labels and bool(labels & state_labels)).sum()
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vietnam_tidy_csv", type=Path)
    parser.add_argument("colombia_source_directory", type=Path)
    parser.add_argument("--sivel-january", type=Path, help="Saved January 2002 case result pages")
    parser.add_argument("--vndba-ordering", nargs=2, type=Path, metavar=("PILOT_CSV", "PAIRS_CSV"))
    parser.add_argument("--sivel-party-queues", nargs="+", type=Path, metavar="QUEUE_CSV")
    args = parser.parse_args()
    result = {
        "vietnam": vietnam(args.vietnam_tidy_csv),
        "colombia_cinep_2002_candidates": colombia(args.colombia_source_directory),
    }
    if args.sivel_january:
        result["colombia_sivel_january_2002_candidates"] = sivel(args.sivel_january)
    if args.vndba_ordering:
        result["vietnam_vndba_completion"] = vndba_completion(*args.vndba_ordering)
    if args.sivel_party_queues:
        result["colombia_sivel_party_candidates"] = {
            path.name: sivel_party_candidates(path) for path in args.sivel_party_queues
        }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
