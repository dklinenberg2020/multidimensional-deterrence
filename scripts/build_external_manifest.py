"""Combine the listed checksum registers into one manifest of files kept outside Git.

Raw publisher files, scans and large derived tables live outside the repository.
Their SHA-256 fingerprints are scattered across several registers. This script
collects them into research/external-files.csv so a restored or backed-up
directory can be checked in one pass with verify_external_files.py.
"""
import argparse
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "research"

# register path, column holding the file name, column holding the URL,
# column holding the byte count (or None), suggested directory under the
# workspace root where earlier write-ups say the file was kept, and whether
# the recorded URL serves the file itself or only a landing page.
REGISTERS = [
    ("sources.csv", "filename", "source_url", "bytes", "deterrence-source-files/{country}", "file"),
    ("subdaily/vietnam-1969/source-register.csv", "file", "source_url", "bytes",
     "deterrence-subdaily-sources/vietnam/journals-1969", "file"),
    ("subdaily/vietnam-1969/four-week/supplementary-sources.csv", "file", "original_url", None,
     "deterrence-subdaily-sources/vietnam/division-1969", "file"),
    ("subdaily/el-salvador/source-register.csv", "preserved_filename", "source_url", None,
     "deterrence-subdaily-sources/el-salvador", "auto"),
    ("subdaily/sarajevo/multilingual-source-files.csv", "cloud_source_file", "source_url", None,
     "deterrence-subdaily-sources/bosnia/non-english", "file"),
    ("subdaily/sarajevo/downloaded-reports-2026-11-30.csv", "local_file", "download_url", None,
     "deterrence-subdaily-sources/bosnia", "file"),
    ("subdaily/sarajevo/exhibit-manifest.csv", "local_file", "source_url", None,
     "deterrence-subdaily-sources/bosnia", "file"),
]
INCDA = "https://catalog.archives.gov/medialz/electronic-records/rg-218/INCDA/"

FIELDS = [
    "register", "file", "suggested_location", "source_url", "url_kind", "bytes", "sha256", "note",
]


def register_rows():
    for register, file_column, url_column, bytes_column, location, url_kind in REGISTERS:
        with (RESEARCH / register).open(newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                if not row.get("sha256"):
                    continue
                yield {
                    "register": register,
                    "file": row[file_column],
                    "suggested_location": location.format(country=row.get("country", "")),
                    "source_url": row.get(url_column, ""),
                    "url_kind": url_kind if url_kind != "auto" else (
                        "landing_page" if "/digital_items/" in row.get(url_column, "") else "file"),
                    "bytes": row.get(bytes_column, "") if bytes_column else "",
                    "sha256": row["sha256"].lower(),
                    "note": "",
                }


def audit_rows():
    incda = json.loads((RESEARCH / "audits" / "vietnam-incda.json").read_text())
    for table, digest in sorted(incda["data_sha256"].items()):
        yield {
            "register": "audits/vietnam-incda.json",
            "file": f"INCDA.AR.{table}",
            "suggested_location": "deterrence-subdaily-sources/vietnam/incda",
            "source_url": INCDA + f"INCDA.AR.{table}",
            "url_kind": "file",
            "bytes": "",
            "sha256": digest.lower(),
            "note": "Fixed-width NARA table used by build_vietnam_incda.py",
        }
    yield {
        "register": "long-conflict-screen.md",
        "file": "afg-war-diary.csv.7z",
        "suggested_location": "deterrence-subdaily-sources/long-conflict-screen",
        "source_url": "https://archive.org/download/WikileaksWarDiaryCsv/afg-war-diary.csv.7z",
        "url_kind": "file",
        "bytes": "16076742",
        "sha256": "3d0655b173ea99ccb90c56aff8c344e0336d851101f3068d011344b193737402",
        "note": "Publisher SHA-1 d6b82f955a7beb9589f92e9487c74669d1912a34",
    }


def preserved_rows():
    path = "subdaily/preserved-sources.csv"
    with (RESEARCH / path).open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            yield {"register": path, **row}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=RESEARCH / "external-files.csv")
    args = parser.parse_args()
    seen = set()
    rows = []
    for row in [*register_rows(), *audit_rows(), *preserved_rows()]:
        key = (row["sha256"], row["file"])
        if key in seen:
            continue
        seen.add(key)
        rows.append(row)
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} files to {args.output}")


if __name__ == "__main__":
    main()
