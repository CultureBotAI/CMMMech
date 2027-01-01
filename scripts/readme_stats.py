"""Refresh the catalogue totals in README.md or check them without writing."""

import argparse
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
START = "<!-- catalogue-counts:start -->"
END = "<!-- catalogue-counts:end -->"


def catalogue_counts(directory: Path) -> str:
    counts = []
    for path in directory.rglob("*"):
        if path.is_file() and path.suffix in {".yaml", ".yml"}:
            record = yaml.load(path.read_bytes(), Loader=LOADER)
            counts.append(len(record.get("mechanisms", [])))
    if not counts:
        raise SystemExit("No material records found.")
    return (
        f"The catalogue contains {len(counts)} material records. "
        f"Of these, {sum(n > 0 for n in counts)} describe\n"
        f"{sum(counts)} curated mechanisms."
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    if text.count(START) != 1 or text.count(END) != 1 or text.index(START) > text.index(END):
        raise SystemExit("Expected one catalogue-counts block in README.md.")
    before, rest = text.split(START)
    _, after = rest.split(END)
    counts = catalogue_counts(ROOT / "data/records")
    updated = f"{before}{START}\n{counts}\n{END}{after}"
    if updated != text:
        if args.check:
            raise SystemExit(f"README.md is stale. Run uv run python scripts/readme_stats.py\n{counts}")
        readme.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
