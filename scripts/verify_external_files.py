"""Check a backup or restored workspace against research/external-files.csv.

Files are matched by SHA-256 anywhere under the given root, so the check does
not depend on the original directory layout. With --download, files that are
missing are fetched from their recorded URL into
<root>/<suggested_location>/<file> and kept only if the checksum matches.
Publishers can change or remove files, so a failed download is reported rather
than accepted. An occupied destination is preserved.
"""
import argparse
import csv
import hashlib
from collections import Counter
from os import link
from pathlib import Path
import subprocess
from tempfile import NamedTemporaryFile

MANIFEST = Path(__file__).resolve().parents[1] / "research" / "external-files.csv"


def sha256(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def index(root):
    digests = {}
    for path in root.rglob("*"):
        if path.is_file():
            digests.setdefault(sha256(path), path)
    return digests


def download(row, root):
    url = row["source_url"]
    name = row["file"]
    if not url or row.get("url_kind") != "file":
        return "no direct download (landing page only)"
    target = root / row["suggested_location"] / name
    if target.exists() or target.is_symlink():
        return "destination occupied: existing file preserved"
    target.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=target.parent, delete=False) as handle:
        temporary = Path(handle.name)
    try:
        result = subprocess.run(
            ["curl", "--fail", "--location", "--silent", "--show-error",
             "--retry", "2", "--max-time", "300", "--output", str(temporary), url],
            capture_output=True, text=True,
        )
        if result.returncode:
            return f"download failed: {result.stderr.strip()[:120]}"
        if sha256(temporary) != row["sha256"]:
            return "publisher file changed (checksum mismatch)"
        try:
            link(temporary, target)
        except FileExistsError:
            return "destination occupied: existing file preserved"
        return "restored"
    finally:
        temporary.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--download", action="store_true")
    parser.add_argument("--report", type=Path, help="Optional CSV with one status row per file")
    args = parser.parse_args()
    found = index(args.root) if args.root.exists() else {}
    with MANIFEST.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    statuses = []
    for row in rows:
        if row["sha256"] in found:
            status = "present"
        elif args.download:
            status = download(row, args.root)
        else:
            status = "missing"
        statuses.append((row, status))
    summary = Counter((row["register"], status.split(":")[0]) for row, status in statuses)
    for (register, status), count in sorted(summary.items()):
        print(f"{register}\t{status}\t{count}")
    if args.report:
        with args.report.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle, lineterminator="\n")
            writer.writerow(["register", "file", "sha256", "status"])
            for row, status in statuses:
                writer.writerow([row["register"], row["file"], row["sha256"], status])
    unresolved = sum(status not in {"present", "restored"} for _, status in statuses)
    print(f"{len(rows) - unresolved} of {len(rows)} files present or restored")
    raise SystemExit(1 if unresolved else 0)


if __name__ == "__main__":
    main()
