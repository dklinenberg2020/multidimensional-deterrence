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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vietnam_tidy_csv", type=Path)
    parser.add_argument("colombia_source_directory", type=Path)
    parser.add_argument("--sivel-january", type=Path, help="Saved January 2002 case result pages")
    args = parser.parse_args()
    result = {
        "vietnam": vietnam(args.vietnam_tidy_csv),
        "colombia_cinep_2002_candidates": colombia(args.colombia_source_directory),
    }
    if args.sivel_january:
        result["colombia_sivel_january_2002_candidates"] = sivel(args.sivel_january)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
