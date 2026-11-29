"""Download and audit monthly result pages from CINEP's public SIVeL catalog."""

import argparse
from calendar import monthrange
from concurrent.futures import ThreadPoolExecutor
import csv
from datetime import date
import hashlib
import json
from pathlib import Path
from urllib.parse import urlencode, urljoin, urlsplit
from urllib.request import urlopen

from lxml import html

from audit_priority_timing import DAYPART


HOST = "https://base.nocheyniebla.org"
COLUMNS = [
    "date", "place", "party_as_listed", "classification_as_listed", "time_language_matches",
    "source_file", "source_row", "export_payload_sha256",
]


def month_url(year, month):
    last = monthrange(year, month)[1]
    filters = {
        "filtro[fechaini]": date(year, month, 1).isoformat(),
        "filtro[fechafin]": date(year, month, last).isoformat(),
        **{f"filtro[{field}]": "1" for field in (
            "inc_fecha", "inc_ubicaciones", "inc_presponsables", "inc_tipificacion", "inc_memo",
        )},
        "commit": "Filtrar",
    }
    return f"{HOST}/casos?{urlencode(filters)}"


def acquire_month(output, year, month):
    url = month_url(year, month)
    label = f"{year}-{month:02d}"
    directory = output / label
    directory.mkdir(parents=True, exist_ok=True)
    pages = []
    rows = []
    page_number = 1
    visited_urls = set()
    try:
        while url:
            if url in visited_urls:
                raise ValueError(f"Repeated pagination URL {url}")
            visited_urls.add(url)
            fields = urlsplit(url)
            if fields.scheme != "https" or fields.netloc != urlsplit(HOST).netloc or fields.path != "/casos":
                raise ValueError(f"Unexpected pagination URL {url}")
            path = directory / f"page-{page_number:02d}.html"
            if path.exists():
                raw = path.read_bytes()
            else:
                with urlopen(url, timeout=18) as response:
                    raw = response.read()
            document = html.fromstring(raw)
            table = document.xpath("//table[thead/tr/th[contains(., 'Descripción')]]")
            if len(table) != 1:
                raise ValueError("no uniquely identifiable case table")
            table_rows = table[0].xpath("./tbody/tr")
            current = document.xpath('//em[@aria-current="page"]/text()')
            if not table_rows or (current and current != [str(page_number)]):
                raise ValueError("empty or wrong result page")
            cases = []
            for source_row, line in enumerate(table_rows, 1):
                cells = [" ".join(c.text_content().split()) for c in line.xpath("./td")]
                if len(cells) != 6 or date.fromisoformat(cells[0]).strftime("%Y-%m") != label:
                    raise ValueError("unexpected case layout or date outside the requested month")
                fingerprint = hashlib.sha256(json.dumps(cells[:5], ensure_ascii=False).encode()).hexdigest()
                cases.append([
                    *cells[:4], sum(1 for _ in DAYPART.finditer(cells[4])),
                    str(path.relative_to(output)), source_row, fingerprint,
                ])
            if not path.exists():
                path.write_bytes(raw)
            rows.extend(cases)
            pages.append({"url": url, "file": path.name, "sha256": hashlib.sha256(raw).hexdigest()})
            next_link = document.xpath('//a[@rel="next"]/@href')
            if not next_link:
                url = None
            else:
                url = urljoin(HOST, next_link[0])
                page_number += 1
    except (OSError, ValueError) as error:
        return label, rows, {"complete": False, "pages": pages, "failure": str(error)}
    return label, rows, {"complete": True, "pages": pages}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("year", type=int)
    parser.add_argument("months", nargs="+", type=int, choices=range(1, 13))
    args = parser.parse_args()
    results = {}
    rows = {}
    with ThreadPoolExecutor(max_workers=3) as pool:
        reports = pool.map(lambda month: acquire_month(args.output, args.year, month), sorted(set(args.months)))
        for label, cases, summary in reports:
            print(f"{label}: {len(cases)} rows on {len(summary['pages'])} pages, complete={summary['complete']}", flush=True)
            results[label] = {
                **summary, "rows": len(cases), "rows_with_time_like_text": sum(bool(case[4]) for case in cases),
            }
            for case in cases:
                rows.setdefault(case[-1], case)
    suffix = f"{args.year}-{'-'.join(str(month) for month in sorted(set(args.months)))}"
    with (args.output / f"sivel-{suffix}-review-queue.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(COLUMNS)
        writer.writerows(rows.values())
    manifest = {
        "months": results,
        "distinct_export_payloads": len(rows),
        "rows_with_time_like_text": sum(bool(case[4]) for case in rows.values()),
    }
    (args.output / f"sivel-{suffix}-manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8",
    )


if __name__ == "__main__":
    main()
