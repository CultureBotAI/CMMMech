# Content in the material catalogue

**Record content** filters the whole current table, including on material-kind and process pages. The three signed cells beneath a name use the same ordered profile and show what is visible on the material’s detail page. Filter settings combine with text search, native facets and sorting, and persist in the URL. The strip and legend also appear in the initial HTML.

| Feature | Source on the detail page | Recorded | Not recorded |
|---|---|---:|---:|
| Criticality designations | At least one jurisdiction-specific entry under Criticality Designations, of any classification | 90 | 623 |
| IMA mineral symbol | A displayed IMA symbol next to the material name | 26 | 687 |
| Causal diagram | At least one rendered causal diagram | 211 | 502 |

The counts describe the 713 records at `6257b48f`. All three sections were checked on every published record. A missing symbol describes the record’s documentation. The profile omits grade or polymorph because none of these records display it. A recognized bookmarked state with zero matches remains a zero-result query.

Run `python scripts/adhoc/check_material_content.py --check-site` after generating the site to compare every signed row with the YAML and the linked sections. Add `--url` with the catalogue URL to exercise the filters in Chrome. The static shared component is pinned in `src/cmmmech/claw_facets` and verified offline before generation.
