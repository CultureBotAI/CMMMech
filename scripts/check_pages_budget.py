"""Check the staged Pages upload against the limits documented in README.md."""

import sys
from pathlib import Path

MAX_FILES = 930
MAX_BYTES = 35_000_000


def check_budget(site: Path) -> None:
    if not site.is_dir():
        raise SystemExit(f"Missing Pages directory: {site}")
    files = [p for p in site.rglob("*") if p.is_file()]
    size = sum(p.stat().st_size for p in files)
    usage = f"{len(files)}/{MAX_FILES} files, {size}/{MAX_BYTES} bytes"
    if len(files) > MAX_FILES or size > MAX_BYTES:
        raise SystemExit(f"Pages budget exceeded ({usage})")
    print(f"Pages budget OK ({usage})")


if __name__ == "__main__":
    check_budget(Path(sys.argv[1]))
