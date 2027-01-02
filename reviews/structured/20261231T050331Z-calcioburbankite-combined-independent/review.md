# Independent review of the combined Calcioburbankite record

- Review: 20261231T050331Z-calcioburbankite-combined-independent
- Repository: CultureBotAI/CMMMech
- Started UTC: 2026-12-31T05:00:57Z
- Finished UTC: 2026-12-31T05:03:31Z
- Reviewer: Codex (independent)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The IMA row and run-8 phase sequence agree with the record. Calcite appears before the phase assigned to calcioburbankite. The independent lines of observation support crystallization but supply no run-specific REE assay or isolated yield.

## Scope And Provenance

Both integrated changes: the canonical species identifier and the laboratory phase sequence in run 8 with S2 as separate context. The historical holotype measurements were outside primary verification after the archive refused the download.

Selection: One of the five named records with a changed file hash after integration.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 0551fb5c72d81afa9ce958cb8211f3c7fdaa6fd6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| cmmmech:calcioburbankite | data/records/calcioburbankite.yaml | maintained | Calcioburbankite |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| inspect | passed | True | cmmmech:calcioburbankite | Captured maintained target and schema hashes at the combined head. |
| join | passed | True | cmmmech:calcioburbankite | The combined YAML equals the field-by-field reconciliation of the integration main and original draft from their common base 1296ee20f259. All 3 inline events and 3 distinct sidecar links are present once. The referenced sidecars match their predecessor bytes. |
| record | passed | True | cmmmech:calcioburbankite | One record checked, zero failures. |
| history | passed | True | cmmmech:calcioburbankite | Repository history validation and append-only comparison passed. |

## Scientific And Domain Assessments

### Reconciliation of the two histories

provenance: supported. Targets: cmmmech:calcioburbankite.

The combined YAML equals the field-by-field reconciliation of the integration main and original draft from their common base 1296ee20f259. All 3 inline events and 3 distinct sidecar links are present once. The referenced sidecars match their predecessor bytes.

### Species identifier and mineral composition

identity: supported. Targets: cmmmech:calcioburbankite.

The structured IMA identifier agrees with the dated authority. Its species-level scope preserves the distinction from the burbankite group.

### Abiotic crystallization, pressure inference and product limits

evidence: supported. Targets: cmmmech:calcioburbankite.

Figure 4 establishes the order of visible phase appearances. The record distinguishes estimated pressures and qualitative EDS counts from quantitative compositions. No microbial role, isolated phase mass or REE recovery is supported.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| join | data/records/calcioburbankite.yaml; Combined 0551fb5c72d81afa9ce958cb8211f3c7fdaa6fd6, integration main a81165edf9408d739b18648514c9372b46ac43f5, original draft b4aa6b207926e6be75a3969b92a3436bb9e35c86 | supports | The combined YAML equals the field-by-field reconciliation of the integration main and original draft from their common base 1296ee20f259. All 3 inline events and 3 distinct sidecar links are present once. The referenced sidecars match their predecessor bytes. |
| validator | data/records/calcioburbankite.yaml; Record and history validation | supports | Named schema validation and the repository history check passed. |
| ima | https://cnmnc.units.it/files/editor/IMA_Master_List_(2026-09).pdf; September 2026 IMA list, legend p. 1, Calcioburbankite row p. 35 | supports | The row lists an approved mineral, 1993-001, Canada, with formula Na3(Ca,Ce,Sr,La)3(CO3)5. This identifies the mineral species rather than a recovered REE commodity. |
| run8 | DOI:10.1126/sciadv.adm9118; Yuan et al., Table 1 p. 2, Results pp. 4–5, Figure 4 p. 6 panels p5, p7 and p8, Methods pp. 11–12 | supports | Run 8 homogenized at 690 °C and estimated 9.5 kbar. Cooling produced calcite at 660 °C and 8.9 kbar, then needle-like material assigned to calcioburbankite at 635 °C and 8.0 kbar. The pressure estimate uses the calcite Raman band. Post-run BSE, EDS and Raman relate to a mixed, water-rinsed assemblage. The table's Na2O, REE and REE/Na fields for run 8 are blank dashes. |
| s2 | DOI:10.1126/sciadv.adm9118; Supplementary text p. 2 and Figure S2 p. 9, lower-pressure melt–fluid experiment | supports | Separate S2 panels label 675 °C at 3.8 kbar and a calcioburbankite assignment at 620 °C and 3.3 kbar. BSE/EDS support the post-run assemblage. S2 supplies neither a Raman panel nor a replicate of run 8. |

## Limits And Additional Notes

- Not checked: the 1995 holotype paper, its three-grain chemistry, calculated CO2, IR and diffraction limits, and the Table 2 mean/range anomalies. The cited archive returned HTTP 403 once. The later 2001 structure is outside the record’s accepted scope.
- No linked update was visible in the inspected Crossref and JATS metadata for the 2024 experiment. That search cannot rule out other corrections.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261231T050331Z-calcioburbankite-combined-independent
kind: record
repository: CultureBotAI/CMMMech
title: Independent review of the combined Calcioburbankite record
started_at: '2026-12-31T05:00:57Z'
finished_at: '2026-12-31T05:03:31Z'
reviewer:
  identity: Codex
  kind: agent
  model: GPT-6
  independence: independent
  independence_basis: The review team did not author the source records, their earlier
    reviews or the integration. It compared the exact file with both histories and
    evaluated the scientific evidence separately.
skill: .claude/skills/review-record/SKILL.md
completion: partial
verdict: pass_with_limitations
scientific_review: true
summary: The IMA row and run-8 phase sequence agree with the record. Calcite appears
  before the phase assigned to calcioburbankite. The independent lines of observation
  support crystallization but supply no run-specific REE assay or isolated yield.
source:
  git_revision: 0551fb5c72d81afa9ce958cb8211f3c7fdaa6fd6
  state: working_tree
  inputs:
  - path: data/records/calcioburbankite.yaml
    sha256: 2dc876c0b92323867205cb8c210d9c5e773234f13a166538aea67aebdefaf0f7
    role: target
  - path: src/cmmmech/schema/cmmmech.yaml
    sha256: 8141cecb3e1abf908515fd86c21da808c6b2d611a83eaaea20da80e2018ed781
    role: context
scope:
  description: 'Both integrated changes: the canonical species identifier and the
    laboratory phase sequence in run 8 with S2 as separate context. The historical
    holotype measurements were outside primary verification after the archive refused
    the download.'
  selection: One of the five named records with a changed file hash after integration.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - cmmmech:calcioburbankite
targets:
- target_id: cmmmech:calcioburbankite
  path: data/records/calcioburbankite.yaml
  label: Calcioburbankite
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CMMMech
    path: data/records/calcioburbankite.yaml
    role: maintained record
checks:
- check_id: inspect
  name: inspect
  required: true
  status: passed
  command: .venv/bin/python scripts/record_review.py inspect --targets .temp/review-inputs/calcioburbankite/targets.yaml
    --input src/cmmmech/schema/cmmmech.yaml
  exit_code: 0
  expected_exit_code: 0
  summary: Captured maintained target and schema hashes at the combined head.
  target_ids:
  - cmmmech:calcioburbankite
  evidence_ids:
  - join
- check_id: join
  name: join
  required: true
  status: passed
  command: .venv/bin/python .temp/check-join.py calcioburbankite 727
  exit_code: 0
  expected_exit_code: 0
  summary: The combined YAML equals the field-by-field reconciliation of the integration
    main and original draft from their common base 1296ee20f259. All 3 inline events
    and 3 distinct sidecar links are present once. The referenced sidecars match their
    predecessor bytes.
  target_ids:
  - cmmmech:calcioburbankite
  evidence_ids:
  - join
- check_id: record
  name: record
  required: true
  status: passed
  command: .venv/bin/cmmmech validate data/records/calcioburbankite.yaml --require-records
  exit_code: 0
  expected_exit_code: 0
  summary: One record checked, zero failures.
  target_ids:
  - cmmmech:calcioburbankite
  evidence_ids:
  - validator
- check_id: history
  name: history
  required: true
  status: passed
  command: .venv/bin/cmmmech validate-history --base 0551fb5c72d81afa9ce958cb8211f3c7fdaa6fd6
  exit_code: 0
  expected_exit_code: 0
  summary: Repository history validation and append-only comparison passed.
  target_ids:
  - cmmmech:calcioburbankite
  evidence_ids:
  - validator
evidence:
- evidence_id: join
  kind: record_content
  reference: data/records/calcioburbankite.yaml
  snapshot_sha256: 2dc876c0b92323867205cb8c210d9c5e773234f13a166538aea67aebdefaf0f7
  locator: Combined 0551fb5c72d81afa9ce958cb8211f3c7fdaa6fd6, integration main a81165edf9408d739b18648514c9372b46ac43f5,
    original draft b4aa6b207926e6be75a3969b92a3436bb9e35c86
  accessed_at: '2026-12-31T05:03:31Z'
  support: supports
  summary: The combined YAML equals the field-by-field reconciliation of the integration
    main and original draft from their common base 1296ee20f259. All 3 inline events
    and 3 distinct sidecar links are present once. The referenced sidecars match their
    predecessor bytes.
- evidence_id: validator
  kind: validation
  reference: data/records/calcioburbankite.yaml
  locator: Record and history validation
  accessed_at: '2026-12-31T05:03:31Z'
  support: supports
  summary: Named schema validation and the repository history check passed.
- evidence_id: ima
  kind: authority
  reference: https://cnmnc.units.it/files/editor/IMA_Master_List_(2026-09).pdf
  locator: September 2026 IMA list, legend p. 1, Calcioburbankite row p. 35
  support: supports
  summary: The row lists an approved mineral, 1993-001, Canada, with formula Na3(Ca,Ce,Sr,La)3(CO3)5.
    This identifies the mineral species rather than a recovered REE commodity.
  snapshot_sha256: 2257c653491b346669ee5d38c98226a2bddbec0562a3675043730a01ca146973
  accessed_at: '2026-12-31T05:02:22Z'
- evidence_id: run8
  kind: primary_source
  reference: DOI:10.1126/sciadv.adm9118
  locator: Yuan et al., Table 1 p. 2, Results pp. 4–5, Figure 4 p. 6 panels p5, p7
    and p8, Methods pp. 11–12
  support: supports
  summary: Run 8 homogenized at 690 °C and estimated 9.5 kbar. Cooling produced calcite
    at 660 °C and 8.9 kbar, then needle-like material assigned to calcioburbankite
    at 635 °C and 8.0 kbar. The pressure estimate uses the calcite Raman band. Post-run
    BSE, EDS and Raman relate to a mixed, water-rinsed assemblage. The table's Na2O,
    REE and REE/Na fields for run 8 are blank dashes.
  snapshot_sha256: ca4fedd5fe5a109960621a43261ea2c2dc363506da99e540da0386fdbc2329f2
  accessed_at: '2026-12-31T05:02:06Z'
- evidence_id: s2
  kind: primary_source
  reference: DOI:10.1126/sciadv.adm9118
  locator: Supplementary text p. 2 and Figure S2 p. 9, lower-pressure melt–fluid experiment
  support: supports
  summary: Separate S2 panels label 675 °C at 3.8 kbar and a calcioburbankite assignment
    at 620 °C and 3.3 kbar. BSE/EDS support the post-run assemblage. S2 supplies neither
    a Raman panel nor a replicate of run 8.
  snapshot_sha256: d9d2b183e985de39dee01f2859a7ee47295a1f74f1609d09b31d966bc3f2ff34
  accessed_at: '2026-12-31T05:02:17Z'
assessments:
- assessment_id: join
  area: provenance
  topic: Reconciliation of the two histories
  outcome: supported
  summary: The combined YAML equals the field-by-field reconciliation of the integration
    main and original draft from their common base 1296ee20f259. All 3 inline events
    and 3 distinct sidecar links are present once. The referenced sidecars match their
    predecessor bytes.
  evidence_ids:
  - join
  - validator
  target_ids:
  - cmmmech:calcioburbankite
- assessment_id: identity
  area: identity
  topic: Species identifier and mineral composition
  outcome: supported
  summary: The structured IMA identifier agrees with the dated authority. Its species-level
    scope preserves the distinction from the burbankite group.
  evidence_ids:
  - ima
  target_ids:
  - cmmmech:calcioburbankite
- assessment_id: formation
  area: evidence
  topic: Abiotic crystallization, pressure inference and product limits
  outcome: supported
  summary: Figure 4 establishes the order of visible phase appearances. The record
    distinguishes estimated pressures and qualitative EDS counts from quantitative
    compositions. No microbial role, isolated phase mass or REE recovery is supported.
  evidence_ids:
  - run8
  - s2
  target_ids:
  - cmmmech:calcioburbankite
findings: []
actions: []
limitations:
- 'Not checked: the 1995 holotype paper, its three-grain chemistry, calculated CO2,
  IR and diffraction limits, and the Table 2 mean/range anomalies. The cited archive
  returned HTTP 403 once. The later 2001 structure is outside the record’s accepted
  scope.'
- No linked update was visible in the inspected Crossref and JATS metadata for the
  2024 experiment. That search cannot rule out other corrections.
related_reviews:
- repository: CultureBotAI/CMMMech
  review_id: 20261016T082407Z-calcioburbankite-round115-independent
  relationship: Predecessor observation of this maintained record. This round assesses
    the combined file.
- repository: CultureBotAI/CMMMech
  review_id: 20261021T175933Z-calcioburbankite-formation-independent
  relationship: Predecessor observation of this maintained record. This round assesses
    the combined file.
```
