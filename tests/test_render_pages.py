"""Tests for CMMMech static site generation."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]

spec = importlib.util.spec_from_file_location("render_pages", ROOT / "scripts/render_pages.py")
render_pages = importlib.util.module_from_spec(spec)
spec.loader.exec_module(render_pages)

PAGES_DIR = render_pages.PAGES_DIR
RECORDS_DIR = render_pages.RECORDS_DIR
REPO_ROOT = render_pages.REPO_ROOT
render_main = render_pages.main


def test_record_content_matches_each_source_and_rendered_detail():
    subprocess.run([sys.executable, "scripts/adhoc/check_material_content.py", "--check-site"],
                   cwd=ROOT, check=True)


def test_site_pages_exist_and_match_corpus():
    assert PAGES_DIR.exists(), "pages/ directory does not exist; run `just render`"
    assert (PAGES_DIR / ".nojekyll").exists()
    assert (PAGES_DIR / "style.css").exists()
    assert (PAGES_DIR / "theme-toggle.js").exists()
    assert (PAGES_DIR / "record-browser.js").exists()
    assert (PAGES_DIR / "index.html").exists()
    assert (PAGES_DIR / "browse.html").exists()
    assert (PAGES_DIR / "index.json").exists()

    root_index = REPO_ROOT / "index.html"
    assert root_index.exists(), "root redirect index.html does not exist"
    assert 'url=pages/index.html' in root_index.read_text(encoding="utf-8")


def test_render_check_succeeds_without_drift():
    exit_code = render_main(["--check"])
    assert exit_code == 0, "pages/ is out of sync with data/records/; run `just render`"


def test_index_json_covers_all_records():
    index_path = PAGES_DIR / "index.json"
    data = json.loads(index_path.read_text(encoding="utf-8"))
    record_files = list(RECORDS_DIR.glob("*.yaml"))
    assert len(data) == len(record_files)

    slugs = {entry["slug"] for entry in data}
    for rf in record_files:
        assert rf.stem in slugs, f"Missing {rf.stem} in index.json"


@pytest.mark.parametrize("slug", ["cobalt", "neodymium", "lithium", "aluminium", "copper"])
def test_sample_material_pages_content(slug):
    page_path = PAGES_DIR / "materials" / f"{slug}.html"
    assert page_path.exists(), f"Missing detail page for {slug}"
    content = page_path.read_text(encoding="utf-8")

    yaml_path = RECORDS_DIR / f"{slug}.yaml"
    doc = yaml.safe_load(yaml_path.read_text(encoding="utf-8"))

    # Name and kind must be present
    assert doc["name"] in content
    assert doc["material_kind"].replace("_", " ") in content

    # All identifiers must be present
    for id_entry in doc.get("identifiers") or []:
        assert id_entry["id"] in content

    # All mechanisms must be present
    for m in doc.get("mechanisms") or []:
        assert m["name"] in content
        for org in m.get("organisms") or []:
            assert org["label"] in content


def test_kind_and_process_pages_generated():
    kinds_dir = PAGES_DIR / "kinds"
    assert (kinds_dir / "element.html").exists()
    assert (kinds_dir / "mineral.html").exists()
    assert (kinds_dir / "secondary_resource.html").exists()

    proc_dir = PAGES_DIR / "processes"
    assert (proc_dir / "bioleaching.html").exists()
    assert (proc_dir / "biomineralization.html").exists()


def test_mechanism_heading_and_microbial_badges(tmp_path, monkeypatch):
    cases = {"abiotic": [False], "microbial": [True], "mixed": [False, True]}
    records = [
        (RECORDS_DIR / f"{slug}.yaml", {
            "id": f"cmmmech:{slug}", "name": slug, "material_kind": "mineral",
            "mechanisms": [
                {"id": f"m{i}", "name": f"Example {i}", "process": "other", "microbial": flag}
                for i, flag in enumerate(flags)
            ],
        })
        for slug, flags in cases.items()
    ]
    monkeypatch.setattr(render_pages, "load_records", lambda: records)
    render_pages.render(tmp_path)
    for slug, flags in cases.items():
        html = (tmp_path / "materials" / f"{slug}.html").read_text()
        assert f"<h2>Mechanisms ({len(flags)})</h2>" in html
        assert html.count(">Microbial</span>") == sum(flags)


def test_record_footer_is_independent_of_other_records(tmp_path, monkeypatch):
    def record(slug, *dates):
        return (RECORDS_DIR / f"{slug}.yaml", {
            "id": f"cmmmech:{slug}", "name": slug, "material_kind": "mineral",
            "curation_history": [{"timestamp": f"{date}T12:00:00Z"} for date in dates],
        })

    records = [record("first", "2026-02-01", "2026-01-01"), record("second", "2026-03-01")]
    monkeypatch.setattr(render_pages, "load_records", lambda: records)
    render_pages.render(tmp_path)
    first = tmp_path / "materials/first.html"
    before = first.read_bytes()
    records[1] = record("second", "2026-03-01", "2026-04-01")
    render_pages.render(tmp_path)
    assert first.read_bytes() == before
    footer = first.read_text().split("<footer>")[1]
    assert "2026-02-01" in footer and "corpus digest" not in footer
    assert "2026-04-01" in (tmp_path / "materials/second.html").read_text().split("<footer>")[1]
    for page in ("index.html", "browse.html", "kinds/mineral.html", "map.html", "graph.html"):
        footer = (tmp_path / page).read_text().split("<footer>")[1]
        assert "latest curation 2026-04-01" in footer and "corpus digest" in footer


@pytest.mark.parametrize("later, expected", [
    ("2026-11-10T18:00:00Z", "2026-11-10"),
    ("2026-11-10T23:30:00-02:00", "2026-11-11"),
])
def test_footer_compares_instants_before_displaying_utc_dates(tmp_path, monkeypatch, later, expected):
    def record(slug, *timestamps):
        return (RECORDS_DIR / f"{slug}.yaml", {
            "id": f"cmmmech:{slug}", "name": slug, "material_kind": "mineral",
            "mechanisms": [{"id": "m", "name": "Example", "process": "other"}],
            "curation_history": [{"timestamp": value} for value in timestamps],
        })

    earlier = "2026-11-11T00:01:00+12:00"  # November 10 at 12:01 UTC
    records = [record("forward", earlier, later), record("reverse", later, earlier),
               record("older", earlier), record("undated")]
    monkeypatch.setattr(render_pages, "load_records", lambda: records)
    render_pages.render(tmp_path)

    def footer(page):
        return (tmp_path / page).read_text().split("<footer>")[1]

    for slug in ("forward", "reverse"):
        assert f"record updated {expected}" in footer(f"materials/{slug}.html")
    assert "record updated 2026-11-10" in footer("materials/older.html")
    assert "record updated" not in footer("materials/undated.html")
    for page in ("index.html", "browse.html", "catalogue-tree.html", "map.html",
                 "graph.html", "kinds/mineral.html", "processes/other.html"):
        assert f"latest curation {expected}" in footer(page)


def test_taxonmech_published_routes_match_the_verified_pin():
    pin = ROOT / "conf" / "taxonmech_published_ids.txt"
    rows = b"".join(line for line in pin.read_bytes().splitlines(keepends=True)
                    if not line.startswith(b"#"))
    # Independently derived from the published index and detail files. See the pin header.
    assert hashlib.sha256(rows).hexdigest() == (
        "3baffe3f91e4bcdf83812d15c220550b06901ad191f03b7d4fef9224a976fbeb"
    )
    ids = rows.decode("ascii").splitlines()
    assert ids == sorted(set(ids))
    for tid in ids:
        assert render_pages.taxonmech_url({"id": tid}) == (
            f"https://culturebotai.github.io/TaxonMech/pages/taxon.html?id={tid}"
        )


def test_taxonmech_links_use_published_ids_or_labelled_searches(tmp_path, monkeypatch):
    doc = {
        "id": "cmmmech:fixture", "name": "Fixture", "material_kind": "mineral",
        "mechanisms": [{
            "id": "m", "name": "Example", "process": "other", "microbial": True,
            "organisms": [
                {"id": "NCBITaxon:562", "label": "Example"},
                {"id": "NCBITaxon:286", "label": "Missing / A&B + % Ω"},
                {"id": "TEST:2", "label": "A/B & C+"},
                {"id": "NCBITaxon:3x", "label": "Third"},
            ],
        }],
    }
    monkeypatch.setattr(render_pages, "load_records", lambda: [(RECORDS_DIR / "fixture.yaml", doc)])
    render_pages.render(tmp_path)
    html = (tmp_path / "materials/fixture.html").read_text()
    root = "https://culturebotai.github.io/TaxonMech/pages/"
    assert f'href="{root}taxon.html?id=NCBITaxon:562"' in html
    assert html.count(f'href="{root}taxon.html?id=') == 1
    assert f'href="{root}browse.html?q=Missing%20%2F%20A%26B%20%2B%20%25%20%CE%A9"' in html
    assert html.count(">[Search TaxonMech]</a>") == 3
    assert html.count(">[TaxonMech]</a>") == 1
    assert 'title="Search TaxonMech for Missing / A&amp;B + % Ω"' in html
    assert f'href="{root}browse.html?q=A%2FB%20%26%20C%2B"' in html
    assert f'href="{root}browse.html?q=Third"' in html
    assert "/TaxonMech/browse.html" not in html
    assert 'href="https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=562"' in html
    assert 'href="https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=286"' in html
    assert "wwwtax.cgi?id=3x" not in html


def test_taxonmech_viewer_limits_apply_even_to_listed_ids(monkeypatch):
    root = "https://culturebotai.github.io/TaxonMech/pages/"
    maximum = "NCBITaxon:9007199254740991"
    oversized = ["NCBITaxon:9007199254740992", "NCBITaxon:" + "7" * 5000]
    invalid = ["NCBITaxon:" + suffix for suffix in (
        "0", "00562", "５６２", "562\n", "562&x=1", "562#fragment", "-1", "3x", "",
    )]
    # Membership alone cannot make a malformed ID safe for the viewer.
    listed = frozenset([maximum, *oversized, *invalid])
    monkeypatch.setattr(render_pages, "published_taxon_ids", lambda: listed)
    for tid in [*invalid, *oversized]:
        assert render_pages.taxonmech_url({"id": tid, "label": "A B"}) == root + "browse.html?q=A%20B"
    for tid in invalid:
        assert render_pages.curie_url(tid) is None
    for tid in [maximum, *oversized]:
        assert render_pages.curie_url(tid) == (
            "https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=" + tid.split(":")[1]
        )
    assert render_pages.taxonmech_url({"id": maximum}) == root + "taxon.html?id=" + maximum
    assert render_pages.taxonmech_url({"id": "NCBITaxon:562", "label": "Test"}) == (
        root + "browse.html?q=Test"
    )


def test_every_schema_process_has_a_reachable_page(tmp_path, monkeypatch):
    schema = yaml.safe_load((ROOT / "src/cmmmech/schema/cmmmech.yaml").read_text())
    processes = schema["enums"]["ProcessType"]["permissible_values"]
    record = {
        "id": "cmmmech:synthetic-processes",
        "name": "Synthetic process coverage",
        "material_kind": "secondary_resource",
        "description": "Synthetic renderer fixture, not scientific evidence.",
        "sources": [{
            "id": "fixture", "title": "Synthetic source",
            "url": "https://example.invalid", "accessed_on": "2026-01-01",
        }],
        "mechanisms": [{
            "id": process, "name": f"Synthetic {process}", "process": process,
            "microbial": False, "description": "Synthetic mechanism.",
            "context": "Renderer contract only.",
            "evidence": [{"source_ref": "fixture", "supports": "support",
                          "explanation": "Synthetic fixture."}],
        } for process in processes],
    }
    monkeypatch.setattr(render_pages, "load_records", lambda: [
        (ROOT / "data/records/synthetic-processes.yaml", record),
    ])
    output = tmp_path / "site"
    render_pages.render(output)
    index = (output / "index.html").read_text()
    graph = (output / "graph.html").read_text()
    graph_data = json.loads(graph.split(
        '<script id="mech-graph-data" type="application/json">', 1,
    )[1].split("</script>", 1)[0])
    nodes = {node["id"]: node for node in graph_data["nodes"]}
    for process in processes:
        relative = f"processes/{process}.html"
        assert (output / relative).is_file(), f"Missing process page: {relative}"
        assert f'href="{relative}"' in index
        assert nodes[f"proc:{process}"]["href"] == relative
        assert record["name"] in (output / relative).read_text()
    for edge in graph_data["edges"]:
        assert edge["source"] in nodes
        assert edge["target"] in nodes


def test_protein_examples_and_causal_graphs_rendered():
    assert (
        render_pages.curie_url("NCBIfam:TIGR01234")
        == "https://www.ebi.ac.uk/interpro/entry/ncbifam/TIGR01234"
    )
    assert (
        render_pages.curie_url("UniProtKB:Q747K6")
        == "https://www.uniprot.org/uniprotkb/Q747K6"
    )

    akaganeite_html = (PAGES_DIR / "materials" / "akaganeite.html").read_text(encoding="utf-8")
    assert "UniProtKB:Q747K6" in akaganeite_html
    assert "https://www.uniprot.org/uniprotkb/Q747K6" in akaganeite_html
    assert "SWISS_PROT" in akaganeite_html
    assert "Causal Graphs &amp; Molecular Pathways" in akaganeite_html
    assert 'class="causal-diagram"' in akaganeite_html
    assert 'href="#record-graph-1-edge-1"' in akaganeite_html
    assert 'id="record-graph-1-edge-1"' in akaganeite_html
    assert "causal-node-pca_imch_cbcl_akaganeite_pathway-imch_cytochrome" in akaganeite_html

    manganese_html = (PAGES_DIR / "materials" / "manganese.html").read_text(encoding="utf-8")
    assert "UNGROUNDED" in manganese_html
    assert "UPI000164C1D1" in manganese_html
    assert "UniProtKB:B0KQT1" in manganese_html
    assert "UniProtKB:B0KSN7" in manganese_html

    browse_html = (PAGES_DIR / "browse.html").read_text(encoding="utf-8")
    assert "uniprotkb:q747k6" in browse_html
    assert "imch_geosl" in browse_html


def test_unified_facets_search_and_map():
    index_html = (PAGES_DIR / "index.html").read_text(encoding="utf-8")
    assert 'class="hero-search"' in index_html
    assert 'href="map.html"' in index_html

    browse_html = (PAGES_DIR / "browse.html").read_text(encoding="utf-8")
    assert 'class="browse-layout"' in browse_html
    assert '<aside class="facet-sidebar"' in browse_html

    map_html = (PAGES_DIR / "map.html").read_text(encoding="utf-8")
    assert 'class="browse-layout"' in map_html
    assert '<aside class="facet-sidebar"' in map_html
    assert 'id="corpus-map"' in map_html
    assert "BAAI/bge-large-en-v1.5" in map_html

    cobalt_html = (PAGES_DIR / "materials" / "cobalt.html").read_text(encoding="utf-8")
    assert 'class="page-search"' in cobalt_html


def test_ima_symbol_and_polymorph_or_grade_rendered(tmp_path):
    doc = {
        "id": "cmmmech:silicon-carbide",
        "name": "Silicon carbide",
        "material_kind": "commodity",
        "ima_symbol": "Moi",
        "polymorph_or_grade": "3C-SiC",
        "description": "Cubic beta-silicon carbide polytype.",
        "sources": [
            {
                "id": "src_test",
                "title": "Test source",
                "url": "https://example.org/sic",
                "accessed_on": "2026-10-21",
            }
        ],
    }
    rec_path = tmp_path / "silicon-carbide.yaml"
    rec_path.write_text(yaml.safe_dump(doc), encoding="utf-8")
    prepared = render_pages.prepare_record_data(rec_path, doc)
    assert prepared["ima_symbol"] == "Moi"
    assert prepared["polymorph_or_grade"] == "3C-SiC"
    assert "moi" in prepared["search_text"]
    assert "3c-sic" in prepared["search_text"]

    env = render_pages.Environment(
        loader=render_pages.FileSystemLoader(str(render_pages.TEMPLATES_DIR)),
        autoescape=render_pages.select_autoescape(["html"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    env.filters["curie_url"] = render_pages.curie_url
    env.filters["diagram_layout"] = render_pages.diagram_layout
    env.globals["build_provenance"] = {
        "total_materials": 1,
        "total_mechanisms": 0,
        "latest_curation": "2026-10-21",
        "corpus_digest": "000000000000",
    }
    html = env.get_template("material.html").render(
        root="../",
        r=prepared,
        source_path="data/records/silicon-carbide.yaml",
    )
    assert "IMA: Moi" in html
    assert "Grade / Polymorph: 3C-SiC" in html


def test_remove_tree_falls_back_when_shutil_rmtree_blocked(tmp_path, monkeypatch):
    out_dir = tmp_path / "pages"
    nested_dir = out_dir / "materials"
    nested_dir.mkdir(parents=True)
    (out_dir / "index.html").write_text("<html></html>", encoding="utf-8")
    (nested_dir / "cobalt.html").write_text("<html>cobalt</html>", encoding="utf-8")

    def _blocked_rmtree(_path):
        raise PermissionError(1, "Operation not permitted", str(_path))

    monkeypatch.setattr(render_pages.shutil, "rmtree", _blocked_rmtree)
    assert render_pages._remove_tree(out_dir) is True
    assert not out_dir.exists()


def test_sync_rendered_tree_updates_in_place_when_remove_tree_blocked(tmp_path, monkeypatch):
    src_dir = tmp_path / "src_pages"
    dst_dir = tmp_path / "dst_pages"
    (src_dir / "materials").mkdir(parents=True)
    (dst_dir / "materials").mkdir(parents=True)
    (src_dir / "index.html").write_text("<html>unchanged</html>", encoding="utf-8")
    (dst_dir / "index.html").write_text("<html>unchanged</html>", encoding="utf-8")
    (src_dir / "materials" / "cobalt.html").write_text("<html>updated</html>", encoding="utf-8")
    (dst_dir / "materials" / "cobalt.html").write_text("<html>old</html>", encoding="utf-8")
    (dst_dir / "materials" / "stale.html").write_text("<html>stale</html>", encoding="utf-8")

    monkeypatch.setattr(render_pages, "_remove_tree", lambda _path: False)
    render_pages._sync_rendered_tree(src_dir, dst_dir)

    assert (dst_dir / "index.html").read_text(encoding="utf-8") == "<html>unchanged</html>"
    assert (dst_dir / "materials" / "cobalt.html").read_text(encoding="utf-8") == "<html>updated</html>"
    assert not (dst_dir / "materials" / "stale.html").exists()




