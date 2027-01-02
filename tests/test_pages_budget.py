"""Check both limits on the complete upload directory."""

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("check_pages_budget", ROOT / "scripts/check_pages_budget.py")
budget = importlib.util.module_from_spec(spec)
spec.loader.exec_module(budget)


def test_pages_budget_includes_hidden_files_and_generated_downloads(tmp_path, monkeypatch):
    monkeypatch.setattr(budget, "MAX_FILES", 3)
    monkeypatch.setattr(budget, "MAX_BYTES", 5)
    (tmp_path / ".nojekyll").touch()
    (tmp_path / "index.html").write_bytes(b"ok")
    downloads = tmp_path / "pages" / "downloads"
    downloads.mkdir(parents=True)
    asset = downloads / "records.gz"
    budget.check_budget(tmp_path)
    asset.write_bytes(b"abc")
    budget.check_budget(tmp_path)

    asset.write_bytes(b"abcd")
    with pytest.raises(SystemExit, match="6/5 bytes"):
        budget.check_budget(tmp_path)

    asset.write_bytes(b"abc")
    (downloads / "manifest.json").touch()
    with pytest.raises(SystemExit, match="4/3 files"):
        budget.check_budget(tmp_path)
