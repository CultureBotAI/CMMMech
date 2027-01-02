#!/usr/bin/env python3
"""Render the browsable GitHub Pages site under pages/ from data/records/.

Usage:
    python scripts/render_pages.py
    python scripts/render_pages.py --check
    python scripts/render_pages.py --out /tmp/site
"""

from __future__ import annotations

import argparse
import filecmp
import hashlib
import json
import re
import shutil
import sys
import tempfile
from collections import defaultdict
from datetime import UTC, datetime
from functools import cache
from pathlib import Path
from typing import Any
from urllib.parse import quote

import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape

from cmmmech.claw_facets.facets import STATES, Facets, verify
from cmmmech.site_diagram import diagram_layout

CONTENT_PROFILE = {"version": 1, "features": [
    {"key": "criticality", "short": "List", "label": "Criticality designations"},
    {"key": "symbol", "short": "IMA", "label": "IMA mineral symbol"},
    {"key": "diagram", "short": "Fig", "label": "Causal diagram"},
]}
FACET_ASSETS = Path(__file__).resolve().parents[1] / "src/cmmmech/claw_facets"

REPO_ROOT = Path(__file__).resolve().parents[1]
TEMPLATES_DIR = REPO_ROOT / "src" / "cmmmech" / "templates"
RECORDS_DIR = REPO_ROOT / "data" / "records"
PAGES_DIR = REPO_ROOT / "pages"
TAXONMECH_IDS = REPO_ROOT / "conf" / "taxonmech_published_ids.txt"
TAXONMECH_ROOT = "https://culturebotai.github.io/TaxonMech/pages/"
TAXONMECH_SEARCH = TAXONMECH_ROOT + "browse.html?q="

KIND_LABELS = {
    "element": "Elements",
    "mineral": "Minerals",
    "secondary_resource": "Secondary Resources",
    "commodity": "Commodities",
    "primary_resource": "Primary Resources",
    "mineral_group": "Mineral Groups",
}

KIND_BLURBS = {
    "element": "Chemical elements distinct from ores, alloys, and waste streams.",
    "mineral": "Naturally occurring crystalline inorganic substances with defined IMA mineral status.",
    "secondary_resource": "Post-consumer and industrial byproducts including spent batteries, slags, red mud, and scrap.",
    "commodity": "Aggregated commercial products, traded raw materials, and manufactured chemical compounds.",
    "primary_resource": "Raw unrefined geological deposits, mined ores, and run-of-mine materials.",
    "mineral_group": "Mineral supergroups and solid-solution series sharing related crystal structures.",
}

PROCESS_LABELS = {
    "bioleaching": "Bioleaching",
    "biomineralization": "Biomineralization",
    "redox_transformation": "Redox Transformation",
    "biosorption": "Biosorption",
    "separation": "Separation",
    "recovery": "Recovery",
    "recycling": "Recycling",
    "other": "Other Transformations",
}

PROCESS_BLURBS = {
    "bioleaching": "Microbial solubilization and mobilization of target metals from ores, concentrates, and wastes.",
    "biomineralization": "Biological precipitation, crystallization, and synthesis of mineral phases or nanoparticles.",
    "redox_transformation": "Oxidation-reduction reactions that alter metal valence states; microbial involvement is specified in each record.",
    "biosorption": "Passive binding and retention of metal ions by microbial cell walls and biomass.",
    "separation": "Selective partitioning by biological or abiotic processes. See each record for microbial involvement, experimental conditions and recovery limits.",
    "recovery": "Integrated microbial processing schemes yielding concentrated or isolated materials.",
    "recycling": "Reuse and reprocessing of materials. See each record for microbial involvement, experimental conditions and recovery limits.",
    "other": "Complex community transformations, multi-stage processes, or unclassified interactions.",
}

PREFIX_URL = {
    "CHEBI": "https://www.ebi.ac.uk/chebi/CHEBI:",
    "NCBITaxon": "https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=",
    "DOI": "https://doi.org/",
    "PMID": "https://pubmed.ncbi.nlm.nih.gov/",
    "GO": "http://purl.obolibrary.org/obo/GO_",
    "UniProtKB": "https://www.uniprot.org/uniprotkb/",
    "InterPro": "https://www.ebi.ac.uk/interpro/entry/InterPro/",
    "Pfam": "https://www.ebi.ac.uk/interpro/entry/pfam/",
    "NCBIfam": "https://www.ebi.ac.uk/interpro/entry/ncbifam/",
    "ComplexPortal": "https://www.ebi.ac.uk/complexportal/complex/",
    "EC": "https://www.ebi.ac.uk/intenz/query?cmd=SearchEC&ec=",
}


@cache
def published_taxon_ids() -> frozenset[str]:
    return frozenset(
        line for line in TAXONMECH_IDS.read_text(encoding="ascii").splitlines()
        if line and not line.startswith("#")
    )


def ncbi_taxon(value: object, *, viewer: bool = False) -> bool:
    if not isinstance(value, str) or not re.fullmatch(r"NCBITaxon:[1-9][0-9]*", value):
        return False
    if not viewer:
        return True
    # Only the TaxonMech viewer converts the digits to a JavaScript Number.
    digits = value.removeprefix("NCBITaxon:")
    return len(digits) <= 16 and int(digits) <= 2**53 - 1


def curie_url(curie: str) -> str | None:
    if not isinstance(curie, str) or ":" not in curie:
        return None
    prefix, local = curie.split(":", 1)
    if prefix == "NCBITaxon" and not ncbi_taxon(curie):
        return None
    base = PREFIX_URL.get(prefix)
    return f"{base}{local}" if base else None


def taxonmech_url(organism: dict[str, Any]) -> str:
    oid = organism.get("id") or ""
    if ncbi_taxon(oid, viewer=True) and oid in published_taxon_ids():
        return f"{TAXONMECH_ROOT}taxon.html?id={oid}"
    return TAXONMECH_SEARCH + quote(str(organism.get("label") or oid), safe="")


def load_records() -> list[tuple[Path, dict[str, Any]]]:
    records = []
    for path in sorted(RECORDS_DIR.glob("*.yaml")):
        doc = yaml.safe_load(path.read_text(encoding="utf-8"))
        if isinstance(doc, dict) and doc.get("name"):
            records.append((path, doc))
    return records


def _collect_protein_example_tokens(pe: dict[str, Any], out: list[str]) -> None:
    out.extend(
        filter(
            None,
            [
                pe.get("uniprot_accession"),
                pe.get("entry_name"),
                pe.get("protein_name"),
                pe.get("gene_symbol"),
                pe.get("complex_portal_id"),
            ],
        )
    )
    for field in ("ec_numbers", "interpro_ids", "pfam_ids", "ncbifam_ids"):
        out.extend(pe.get(field) or [])
    for go in pe.get("go_terms") or []:
        out.extend(filter(None, [go.get("id"), go.get("label")]))


def curation_instant(timestamp: str) -> datetime:
    """Compare events in UTC without depending on the build machine's time zone."""
    instant = datetime.fromisoformat(str(timestamp).upper())
    if instant.tzinfo is None:
        raise ValueError("Curation timestamps must include a time zone")
    return instant.astimezone(UTC)


def curation_date(instant: datetime | None) -> str:
    return instant.date().isoformat() if instant is not None else ""


def prepare_record_data(path: Path, doc: dict[str, Any]) -> dict[str, Any]:
    slug = path.stem
    name = doc.get("name", slug)
    material_kind = doc.get("material_kind", "other")
    ima_symbol = (doc.get("ima_symbol") or "").strip()
    polymorph_or_grade = (doc.get("polymorph_or_grade") or "").strip()
    description = doc.get("description", "").strip()

    # Identifiers with URLs
    identifiers = []
    for item in doc.get("identifiers") or []:
        cid = item.get("id", "")
        identifiers.append({
            "id": cid,
            "label": item.get("label", ""),
            "url": curie_url(cid),
        })

    # Criticality
    criticality = doc.get("criticality") or []
    is_critical = any(
        str(c.get("classification", "")).lower() in {"critical", "strategic", "high"}
        for c in criticality
    )
    criticality_summary = "; ".join(
        f"{c.get('jurisdiction', '')} {c.get('list_name', '')} ({c.get('classification', '')})"
        for c in criticality
    )

    # Mechanisms
    mechanisms = doc.get("mechanisms") or []
    mechanism_processes = sorted(list({m.get("process") for m in mechanisms if m.get("process")}))

    organisms = []
    seen_orgs = set()
    protein_tokens: list[str] = []
    for m in mechanisms:
        for org in m.get("organisms") or []:
            oid = org.get("id", "")
            if oid not in seen_orgs:
                seen_orgs.add(oid)
                organisms.append({
                    "id": oid,
                    "label": org.get("label", oid),
                    "url": curie_url(oid),
                })
        for pe in m.get("protein_examples") or []:
            _collect_protein_example_tokens(pe, protein_tokens)

    causal_graphs = doc.get("causal_graphs") or []
    for cg in causal_graphs:
        for node in cg.get("nodes") or []:
            protein_tokens.extend(filter(None, [node.get("label"), node.get("gene_symbol")]))
            for pe in node.get("protein_examples") or []:
                _collect_protein_example_tokens(pe, protein_tokens)

    # Search text for client-side filter
    search_parts = [
        name,
        slug,
        material_kind,
        ima_symbol,
        polymorph_or_grade,
        description,
        " ".join(i["id"] for i in identifiers),
        " ".join(i["label"] for i in identifiers),
        " ".join(mechanism_processes),
        " ".join(o["label"] for o in organisms),
        " ".join(o["id"] for o in organisms),
        " ".join(protein_tokens),
        criticality_summary,
    ]
    search_text = " ".join(filter(None, search_parts)).lower()

    # Evidence boundary summary
    evidence_boundary = ""
    for m in mechanisms:
        ctx = m.get("context", "")
        if ctx:
            evidence_boundary = ctx[:120] + ("…" if len(ctx) > 120 else "")
            break

    history = doc.get("curation_history") or []
    return {
        "slug": slug,
        "name": name,
        "material_kind": material_kind,
        "ima_symbol": ima_symbol,
        "polymorph_or_grade": polymorph_or_grade,
        "description": description,
        "identifiers": identifiers,
        "criticality": criticality,
        "is_critical": is_critical,
        "criticality_summary": criticality_summary,
        "mechanisms": mechanisms,
        "causal_graphs": causal_graphs,
        "mechanism_processes": mechanism_processes,
        "organisms": organisms,
        "sources": doc.get("sources") or [],
        "curation_history": history,
        "latest_curation_at": max(
            (curation_instant(event["timestamp"]) for event in history if event.get("timestamp")),
            default=None,
        ),
        "page": f"materials/{slug}.html",
        "search_text": search_text,
        "evidence_boundary": evidence_boundary,
        "raw_doc": doc,
    }


def render(out_dir: Path) -> None:
    env = Environment(
        loader=FileSystemLoader(str(TEMPLATES_DIR)),
        autoescape=select_autoescape(["html"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    env.filters["curie_url"] = curie_url
    env.filters["diagram_layout"] = diagram_layout
    env.globals.update(facets=Facets(CONTENT_PROFILE), content_profile=CONTENT_PROFILE,
                       state_labels={name: label for name, _, label in STATES.values()})

    raw_records = load_records()
    records_data = [prepare_record_data(p, d) for p, d in raw_records]
    for record in records_data:
        # These are the same conditions that display the three sections on material.html.
        indicators = {"criticality": record["criticality"], "symbol": record["ima_symbol"],
                      "diagram": record["causal_graphs"]}
        record["content_vector"] = "".join(
            "+" if indicators[f["key"]] else "-" for f in CONTENT_PROFILE["features"]
        )

    # Group by kind and process
    by_kind = defaultdict(list)
    by_process = defaultdict(list)
    for r in records_data:
        by_kind[r["material_kind"]].append(r)
        for proc in r["mechanism_processes"]:
            by_process[proc].append(r)

    kinds_counts = [
        (k, len(by_kind[k]))
        for k in ["element", "mineral", "secondary_resource", "commodity", "primary_resource", "mineral_group"]
        if k in by_kind
    ]
    process_order = [*PROCESS_LABELS, *sorted(by_process.keys() - PROCESS_LABELS.keys())]
    process_counts = [
        (p, len(by_process[p]))
        for p in process_order
        if p in by_process
    ]

    total_materials = len(records_data)
    total_mechanisms = sum(len(r["mechanisms"]) for r in records_data)
    materials_with_mechs = sum(1 for r in records_data if r["mechanisms"])
    critical_materials_count = sum(1 for r in records_data if r["is_critical"])

    latest_curation = max(
        (r["latest_curation_at"] for r in records_data if r["latest_curation_at"] is not None),
        default=None,
    )
    digest_payload = json.dumps(
        [
            (
                r["slug"],
                r["name"],
                r["material_kind"],
                len(r["mechanisms"]),
                len(r.get("curation_history") or []),
            )
            for r in records_data
        ],
        separators=(",", ":"),
    ).encode("utf-8")
    build_provenance = {
        "total_materials": total_materials,
        "total_mechanisms": total_mechanisms,
        "latest_curation": curation_date(latest_curation),
        "corpus_digest": hashlib.sha256(digest_payload).hexdigest()[:12],
    }
    env.globals["build_provenance"] = build_provenance

    # Featured materials
    featured_slugs = [
        "cobalt", "neodymium", "lithium", "copper", "nickel", "palladium",
        "tellurium", "gallium", "germanium", "fluorescent-lamp-phosphor",
        "gaas-production-hydroxide-sludge", "chalcopyrite",
    ]
    by_slug = {r["slug"]: r for r in records_data}
    featured = [by_slug[s] for s in featured_slugs if s in by_slug]

    kinds_meta = [
        {
            "id": k,
            "label": KIND_LABELS.get(k, k.replace("_", " ").title()),
            "count": len(by_kind[k]),
            "blurb": KIND_BLURBS.get(k, ""),
            "page": f"kinds/{k}.html",
        }
        for k, _ in kinds_counts
    ]

    processes_meta = [
        {
            "id": p,
            "label": PROCESS_LABELS.get(p, p.replace("_", " ").title()),
            "count": sum(sum(1 for m in r["mechanisms"] if m.get("process") == p) for r in by_process[p]),
            "blurb": PROCESS_BLURBS.get(p, ""),
            "page": f"processes/{p}.html",
        }
        for p, _ in process_counts
    ]

    # Create directories
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "materials").mkdir(parents=True, exist_ok=True)
    (out_dir / "kinds").mkdir(parents=True, exist_ok=True)
    (out_dir / "processes").mkdir(parents=True, exist_ok=True)

    # Assets
    (out_dir / ".nojekyll").write_text("", encoding="utf-8")
    shutil.copy(TEMPLATES_DIR / "style.css", out_dir / "style.css")
    shutil.copy(TEMPLATES_DIR / "theme-toggle.js", out_dir / "theme-toggle.js")
    (out_dir / "record-browser.js").write_text(env.get_template("record-browser.js").render() + "\n", encoding="utf-8")
    for asset in ("record-facets.js", "record-facets.css"):
        shutil.copyfile(FACET_ASSETS / asset, out_dir / asset)

    # Render index.html
    index_html = env.get_template("index.html").render(
        root="",
        total_materials=total_materials,
        total_mechanisms=total_mechanisms,
        materials_with_mechs=materials_with_mechs,
        critical_materials_count=critical_materials_count,
        kinds=kinds_meta,
        processes=processes_meta,
        featured=featured,
    )
    (out_dir / "index.html").write_text(index_html, encoding="utf-8")

    (out_dir / "catalogue-tree.html").write_text(
        env.get_template("catalogue-tree.html").render(root=""), encoding="utf-8"
    )
    # Render browse.html
    browse_html = env.get_template("browse.html").render(
        root="",
        records=records_data,
        kinds_counts=kinds_counts,
        process_counts=process_counts,
    )
    (out_dir / "browse.html").write_text(browse_html, encoding="utf-8")

    # Render map.html
    corpus_map_path = REPO_ROOT / "data" / "embeddings" / "corpus_map.json"
    if corpus_map_path.exists():
        map_data = json.loads(corpus_map_path.read_text(encoding="utf-8"))
        shutil.copy(corpus_map_path, out_dir / "corpus_map.json")
    else:
        map_data = {"model": "", "method": "PaCMAP", "n": 0, "classes": [], "points": []}
    map_data["hrefs"] = {r["slug"]: r["page"] for r in records_data}
    map_html = env.get_template("map.html").render(
        root="",
        map_data=map_data,
        map_data_json=json.dumps(map_data, separators=(",", ":")).replace("</", "<\\/"),
        kinds_counts=kinds_counts,
        process_counts=process_counts,
    )
    (out_dir / "map.html").write_text(map_html, encoding="utf-8")

    # Build and render graph.html (material -> process -> organism mechanism network)
    graph_nodes: list[dict[str, Any]] = []
    graph_edges: list[dict[str, Any]] = []
    seen_nodes: set[str] = set()
    for p_id, p_cnt in process_counts:
        nid = f"proc:{p_id}"
        seen_nodes.add(nid)
        graph_nodes.append({
            "id": nid,
            "label": PROCESS_LABELS.get(p_id, p_id.replace("_", " ").title()),
            "type": "process",
            "kind": p_id,
            "href": f"processes/{p_id}.html",
            "count": p_cnt,
        })
    for r in records_data:
        if not r["mechanisms"]:
            continue
        mat_id = f"mat:{r['slug']}"
        if mat_id not in seen_nodes:
            seen_nodes.add(mat_id)
            graph_nodes.append({
                "id": mat_id,
                "label": r["name"],
                "type": "material",
                "kind": r["material_kind"],
                "critical": r["is_critical"],
                "href": r["page"],
                "count": len(r["mechanisms"]),
            })
        for m in r["mechanisms"]:
            proc = m.get("process") or "other"
            proc_nid = f"proc:{proc}"
            graph_edges.append({
                "source": mat_id,
                "target": proc_nid,
                "process": proc,
                "label": m.get("name", proc),
            })
            for org in (m.get("organisms") or [])[:4]:
                oid = org.get("id") or org.get("label") or ""
                if not oid:
                    continue
                org_nid = f"org:{oid}"
                if org_nid not in seen_nodes:
                    seen_nodes.add(org_nid)
                    graph_nodes.append({
                        "id": org_nid,
                        "label": org.get("label", oid),
                        "type": "organism",
                        "kind": "organism",
                        "href": curie_url(oid) or f"browse.html?q={quote(str(org.get('label', oid)))}",
                        "count": 1,
                    })
                graph_edges.append({
                    "source": proc_nid,
                    "target": org_nid,
                    "process": proc,
                    "label": m.get("name", proc),
                })
    graph_data = {"nodes": graph_nodes, "edges": graph_edges}
    graph_html = env.get_template("graph.html").render(
        root="",
        graph_data=graph_data,
        graph_data_json=json.dumps(graph_data, separators=(",", ":")).replace("</", "<\\/"),
        kinds_counts=kinds_counts,
        process_counts=process_counts,
    )
    (out_dir / "graph.html").write_text(graph_html, encoding="utf-8")

    # Write index.json
    index_json_data = [
        {
            "id": r["raw_doc"]["id"],
            "slug": r["slug"],
            "name": r["name"],
            "material_kind": r["material_kind"],
            "is_critical": r["is_critical"],
            "criticality": [c.get("list_name") for c in r["criticality"]],
            "mechanisms_count": len(r["mechanisms"]),
            "processes": r["mechanism_processes"],
            "organisms": [o["label"] for o in r["organisms"]],
            "page": r["page"],
        }
        for r in records_data
    ]
    (out_dir / "index.json").write_text(
        json.dumps(index_json_data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    # Render kinds/*.html
    for k_meta in kinds_meta:
        k = k_meta["id"]
        k_records = by_kind[k]
        k_html = env.get_template("kind.html").render(
            root="../",
            kind=k_meta,
            records=k_records,
            kinds_counts=kinds_counts,
            process_counts=process_counts,
        )
        (out_dir / "kinds" / f"{k}.html").write_text(k_html, encoding="utf-8")

    # Render processes/*.html
    for p_meta in processes_meta:
        p = p_meta["id"]
        p_records = by_process[p]
        p_html = env.get_template("process.html").render(
            root="../",
            process=p_meta,
            records=p_records,
            kinds_counts=kinds_counts,
            process_counts=process_counts,
        )
        (out_dir / "processes" / f"{p}.html").write_text(p_html, encoding="utf-8")

    # Render materials/*.html
    for p, doc in raw_records:
        r = prepare_record_data(p, doc)
        # Add organism URLs into raw doc mechanisms for rendering
        rendered_r = dict(doc)
        rendered_r["name"] = r["name"]
        rendered_r["material_kind"] = r["material_kind"]
        rendered_r["ima_symbol"] = r["ima_symbol"]
        rendered_r["polymorph_or_grade"] = r["polymorph_or_grade"]
        rendered_r["identifiers"] = r["identifiers"]
        source_path = str(p.relative_to(REPO_ROOT))

        # Enrich mechanisms with urls
        enriched_mechs = []
        for m in r["mechanisms"]:
            m_copy = dict(m)
            enriched_orgs = []
            for org in m.get("organisms") or []:
                oid = org.get("id", "")
                taxon_url = taxonmech_url(org)
                enriched_orgs.append({
                    "id": oid,
                    "label": org.get("label", oid),
                    "url": curie_url(oid),
                    "taxonmech_url": taxon_url,
                    "taxonmech_search": taxon_url.startswith(TAXONMECH_SEARCH),
                })
            m_copy["organisms"] = enriched_orgs
            enriched_mechs.append(m_copy)
        rendered_r["mechanisms"] = enriched_mechs

        mat_html = env.get_template("material.html").render(
            root="../",
            r=rendered_r,
            build_provenance=None,
            record_updated=curation_date(r["latest_curation_at"]),
            source_path=source_path,
        )
        (out_dir / "materials" / f"{r['slug']}.html").write_text(mat_html, encoding="utf-8")

    # Root redirect index.html
    if out_dir.resolve() == PAGES_DIR.resolve():
        root_index = (
            '<!DOCTYPE html>\n'
            '<html lang="en">\n'
            '<head>\n'
            '<meta charset="utf-8">\n'
            '<meta http-equiv="refresh" content="0; url=pages/index.html">\n'
            '<link rel="canonical" href="pages/index.html">\n'
            '<title>Redirecting to CMMMech...</title>\n'
            '</head>\n'
            '<body>\n'
            '<p>Redirecting to <a href="pages/index.html">CMMMech</a>...</p>\n'
            '</body>\n'
            '</html>\n'
        )
        root_index_path = REPO_ROOT / "index.html"
        if not root_index_path.exists() or root_index_path.read_text(encoding="utf-8") != root_index:
            root_index_path.write_text(root_index, encoding="utf-8")


def _remove_tree(path: Path) -> bool:
    """Remove a directory tree, falling back to path-based unlinking when dir_fd unlinkat is blocked."""
    try:
        shutil.rmtree(path)
        return True
    except PermissionError:
        removed_all = True
        for child in sorted(path.rglob("*"), key=lambda p: len(p.parts), reverse=True):
            try:
                if child.is_file() or child.is_symlink():
                    child.unlink()
                elif child.is_dir():
                    child.rmdir()
            except PermissionError:
                removed_all = False
        if removed_all:
            try:
                path.rmdir()
                return True
            except PermissionError:
                return False
        return False


def _sync_rendered_tree(src: Path, dst: Path) -> None:
    """Synchronize rendered files from src into dst, updating only changed files and pruning stale paths."""
    if dst.exists() and _remove_tree(dst):
        shutil.copytree(src, dst)
        return

    dst.mkdir(parents=True, exist_ok=True)
    src_rel_files: set[Path] = set()
    for item in sorted(src.rglob("*")):
        rel = item.relative_to(src)
        target = dst / rel
        if item.is_dir():
            target.mkdir(parents=True, exist_ok=True)
        else:
            src_rel_files.add(rel)
            data = item.read_bytes()
            if not target.exists() or target.read_bytes() != data:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)

    for existing in sorted(dst.rglob("*"), key=lambda p: len(p.parts), reverse=True):
        rel = existing.relative_to(dst)
        if existing.is_file() or existing.is_symlink():
            if rel not in src_rel_files:
                existing.unlink()
        elif existing.is_dir() and not (src / rel).exists():
            existing.rmdir()


def _tree_differs(a: Path, b: Path) -> list[str]:
    diffs: list[str] = []

    def walk(cmp: filecmp.dircmp, prefix: str) -> None:
        diffs.extend(f"{prefix}{n}" for n in cmp.left_only + cmp.right_only + cmp.diff_files)
        for name, sub in cmp.subdirs.items():
            walk(sub, f"{prefix}{name}/")

    walk(filecmp.dircmp(a, b), "")
    return diffs


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=PAGES_DIR)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Render to a temp dir and diff against --out.",
    )
    args = parser.parse_args(argv)
    verify(FACET_ASSETS)

    if args.check:
        with tempfile.TemporaryDirectory() as tmp:
            render(Path(tmp))
            if not args.out.exists():
                print(f"{args.out} does not exist; run `just render`", file=sys.stderr)
                return 1
            diffs = _tree_differs(Path(tmp), args.out)
        if diffs:
            print(
                f"pages/ is stale ({len(diffs)} file(s) differ), e.g. {diffs[:5]}; run `just render`",
                file=sys.stderr,
            )
            return 1
        print("pages/ is current")
        return 0

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        render(tmp_path)
        _sync_rendered_tree(tmp_path, args.out)
    if args.out.resolve() == PAGES_DIR.resolve():
        root_index = (
            '<!DOCTYPE html>\n'
            '<html lang="en">\n'
            '<head>\n'
            '<meta charset="utf-8">\n'
            '<meta http-equiv="refresh" content="0; url=pages/index.html">\n'
            '<link rel="canonical" href="pages/index.html">\n'
            '<title>Redirecting to CMMMech...</title>\n'
            '</head>\n'
            '<body>\n'
            '<p>Redirecting to <a href="pages/index.html">CMMMech</a>...</p>\n'
            '</body>\n'
            '</html>\n'
        )
        root_index_path = REPO_ROOT / "index.html"
        if not root_index_path.exists() or root_index_path.read_text(encoding="utf-8") != root_index:
            root_index_path.write_text(root_index, encoding="utf-8")
    print(f"Rendered CMMMech site under {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
