# Independent review of the combined Brucite record

- Review: 20261231T050347Z-brucite-combined-independent
- Repository: CultureBotAI/CMMMech
- Started UTC: 2026-12-31T05:00:58Z
- Finished UTC: 2026-12-31T05:03:47Z
- Reviewer: Codex (independent)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The mineral identity and field filament encrustation are supported by the authority list and open microscopy/diffraction evidence. The diatom authors report crystals around cells, but their abstract does not establish direct nucleation or a requirement for live cells.

## Scope And Provenance

The combined brucite identity, Prony Bay filament observations and additional diatom capsule mechanism. Access to the diatom claim in this round was limited to its public abstract.

Selection: One of the five named records with a changed file hash after integration.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 0551fb5c72d81afa9ce958cb8211f3c7fdaa6fd6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| cmmmech:brucite | data/records/brucite.yaml | maintained | Brucite |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| inspect | passed | True | cmmmech:brucite | Captured maintained target and schema hashes at the combined head. |
| join | passed | True | cmmmech:brucite | The combined YAML equals the field-by-field reconciliation of the integration main and original draft from their common base 1296ee20f259. All 4 inline events and 4 distinct sidecar links are present once. The referenced sidecars match their predecessor bytes. |
| record | passed | True | cmmmech:brucite | One record checked, zero failures. |
| history | passed | True | cmmmech:brucite | Repository history validation and append-only comparison passed. |

## Scientific And Domain Assessments

### Reconciliation of the two histories

provenance: supported. Targets: cmmmech:brucite.

The combined YAML equals the field-by-field reconciliation of the integration main and original draft from their common base 1296ee20f259. All 4 inline events and 4 distinct sidecar links are present once. The referenced sidecars match their predecessor bytes.

### Grandfathered species and field occurrence

identity: supported. Targets: cmmmech:brucite.

The IMA row establishes species identity. The field data support mineral encrustation associated with filaments. They do not prove cell-directed nucleation, Mg recovery, or a specific causal organism.

### Laboratory diatom capsule association

evidence: supported. Targets: cmmmech:brucite.

The open abstract supports the cautiously worded association and leaves nucleation unresolved. The microscopy and control details below abstract level rely on the predecessor review.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| join | data/records/brucite.yaml; Combined 0551fb5c72d81afa9ce958cb8211f3c7fdaa6fd6, integration main a81165edf9408d739b18648514c9372b46ac43f5, original draft 9f9330b903498f948fedff36db569b455dcd138f | supports | The combined YAML equals the field-by-field reconciliation of the integration main and original draft from their common base 1296ee20f259. All 4 inline events and 4 distinct sidecar links are present once. The referenced sidecars match their predecessor bytes. |
| validator | data/records/brucite.yaml; Record and history validation | supports | Named schema validation and the repository history check passed. |
| ima | https://cnmnc.units.it/files/editor/IMA_Master_List_(2026-09).pdf; IMA master list, September 2026, status legend p. 1 and Brucite row p. 31 | supports | Brucite is Mg(OH)2, G (grandfathered). The year 1818 refers to its original description and is not a numbered species approval. |
| prony | DOI:10.3389/fmicb.2017.00057; Pisapia et al., Results, Figures 2 and 5, Table 1; original PDF p. 8, Figure 3a–d | supports | ST09 has a carbon-rich filament, an Mg/O-rich crust and a brucite-dominated pattern with minor hydrotalcite. The ST07 comparison is Ca/O-rich. Table 1 associates 33 sequences with OTU HPst091-1-1. The nearest cultivated species shares only 88% sequence identity. These observations do not identify a causal strain or rule out abiotic supersaturation. |
| diatom | https://hal.science/hal-02667700; Tesson et al., DOI 10.1016/j.marchem.2007.12.005, public author abstract (en_abstract_s), metadata-only notice | partial | The abstract reports pH 10 after four days in an air-bubbled Phaeodactylum tricornutum culture, crystals around cells, and microscopic and electron-diffraction evidence. The proposed role for surface carboxylate sites is a hypothesis. These are abstract-level observations. |
| previous | 20261021T130835Z-brucite-issue194-final-independent; Finding 194-R1, issue key brucite-tesson-section32-page-range, resolved in the prior review | context_only | The current record retains pp. 65–67. This review did not reassess the closed pages or change the earlier finding’s disposition. |

## Limits And Additional Notes

- Not checked: the closed diatom paper’s sections 2.1, 3.2 and 4.3, Figure 7 axes and band labels, strain stock provenance, T1 timing, matched controls and original diffraction images. An abstract cannot verify those details.
- The field observations and culture results address different organisms and systems. Neither supplies an isolated yield or demonstrates industrial deployment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261231T050347Z-brucite-combined-independent
kind: record
repository: CultureBotAI/CMMMech
title: Independent review of the combined Brucite record
started_at: '2026-12-31T05:00:58Z'
finished_at: '2026-12-31T05:03:47Z'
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
summary: The mineral identity and field filament encrustation are supported by the
  authority list and open microscopy/diffraction evidence. The diatom authors report
  crystals around cells, but their abstract does not establish direct nucleation or
  a requirement for live cells.
source:
  git_revision: 0551fb5c72d81afa9ce958cb8211f3c7fdaa6fd6
  state: working_tree
  inputs:
  - path: data/records/brucite.yaml
    sha256: b2833269585f8bed162967badc8c754746b239d17c3ef8547ce0d2b5d62ef371
    role: target
  - path: src/cmmmech/schema/cmmmech.yaml
    sha256: 8141cecb3e1abf908515fd86c21da808c6b2d611a83eaaea20da80e2018ed781
    role: context
scope:
  description: The combined brucite identity, Prony Bay filament observations and
    additional diatom capsule mechanism. Access to the diatom claim in this round
    was limited to its public abstract.
  selection: One of the five named records with a changed file hash after integration.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - cmmmech:brucite
targets:
- target_id: cmmmech:brucite
  path: data/records/brucite.yaml
  label: Brucite
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CMMMech
    path: data/records/brucite.yaml
    role: maintained record
checks:
- check_id: inspect
  name: inspect
  required: true
  status: passed
  command: .venv/bin/python scripts/record_review.py inspect --targets .temp/review-inputs/brucite/targets.yaml
    --input src/cmmmech/schema/cmmmech.yaml
  exit_code: 0
  expected_exit_code: 0
  summary: Captured maintained target and schema hashes at the combined head.
  target_ids:
  - cmmmech:brucite
  evidence_ids:
  - join
- check_id: join
  name: join
  required: true
  status: passed
  command: .venv/bin/python .temp/check-join.py brucite 659
  exit_code: 0
  expected_exit_code: 0
  summary: The combined YAML equals the field-by-field reconciliation of the integration
    main and original draft from their common base 1296ee20f259. All 4 inline events
    and 4 distinct sidecar links are present once. The referenced sidecars match their
    predecessor bytes.
  target_ids:
  - cmmmech:brucite
  evidence_ids:
  - join
- check_id: record
  name: record
  required: true
  status: passed
  command: .venv/bin/cmmmech validate data/records/brucite.yaml --require-records
  exit_code: 0
  expected_exit_code: 0
  summary: One record checked, zero failures.
  target_ids:
  - cmmmech:brucite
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
  - cmmmech:brucite
  evidence_ids:
  - validator
evidence:
- evidence_id: join
  kind: record_content
  reference: data/records/brucite.yaml
  snapshot_sha256: b2833269585f8bed162967badc8c754746b239d17c3ef8547ce0d2b5d62ef371
  locator: Combined 0551fb5c72d81afa9ce958cb8211f3c7fdaa6fd6, integration main a81165edf9408d739b18648514c9372b46ac43f5,
    original draft 9f9330b903498f948fedff36db569b455dcd138f
  accessed_at: '2026-12-31T05:03:47Z'
  support: supports
  summary: The combined YAML equals the field-by-field reconciliation of the integration
    main and original draft from their common base 1296ee20f259. All 4 inline events
    and 4 distinct sidecar links are present once. The referenced sidecars match their
    predecessor bytes.
- evidence_id: validator
  kind: validation
  reference: data/records/brucite.yaml
  locator: Record and history validation
  accessed_at: '2026-12-31T05:03:47Z'
  support: supports
  summary: Named schema validation and the repository history check passed.
- evidence_id: ima
  kind: authority
  reference: https://cnmnc.units.it/files/editor/IMA_Master_List_(2026-09).pdf
  locator: IMA master list, September 2026, status legend p. 1 and Brucite row p.
    31
  support: supports
  summary: Brucite is Mg(OH)2, G (grandfathered). The year 1818 refers to its original
    description and is not a numbered species approval.
  snapshot_sha256: 2257c653491b346669ee5d38c98226a2bddbec0562a3675043730a01ca146973
  accessed_at: '2026-12-31T05:02:00Z'
- evidence_id: prony
  kind: primary_source
  reference: DOI:10.3389/fmicb.2017.00057
  locator: Pisapia et al., Results, Figures 2 and 5, Table 1; original PDF p. 8, Figure
    3a–d
  support: supports
  summary: ST09 has a carbon-rich filament, an Mg/O-rich crust and a brucite-dominated
    pattern with minor hydrotalcite. The ST07 comparison is Ca/O-rich. Table 1 associates
    33 sequences with OTU HPst091-1-1. The nearest cultivated species shares only
    88% sequence identity. These observations do not identify a causal strain or rule
    out abiotic supersaturation.
  snapshot_sha256: bc45547aad0e0c5489aca2a70fecfe92981dcbf75be9b2087492ea1cfffce241
  accessed_at: '2026-12-31T05:02:29Z'
- evidence_id: diatom
  kind: primary_source
  reference: https://hal.science/hal-02667700
  locator: Tesson et al., DOI 10.1016/j.marchem.2007.12.005, public author abstract
    (en_abstract_s), metadata-only notice
  support: partial
  summary: The abstract reports pH 10 after four days in an air-bubbled Phaeodactylum
    tricornutum culture, crystals around cells, and microscopic and electron-diffraction
    evidence. The proposed role for surface carboxylate sites is a hypothesis. These
    are abstract-level observations.
  snapshot_sha256: 431aba7956b6052ad30e139d6877f8d02d3121326dad88d258f4ecf6dffcf43c
  accessed_at: '2026-12-31T05:02:36Z'
- evidence_id: previous
  kind: prior_review
  reference: 20261021T130835Z-brucite-issue194-final-independent
  locator: Finding 194-R1, issue key brucite-tesson-section32-page-range, resolved
    in the prior review
  support: context_only
  summary: The current record retains pp. 65–67. This review did not reassess the
    closed pages or change the earlier finding’s disposition.
  accessed_at: '2026-12-31T05:03:47Z'
assessments:
- assessment_id: join
  area: provenance
  topic: Reconciliation of the two histories
  outcome: supported
  summary: The combined YAML equals the field-by-field reconciliation of the integration
    main and original draft from their common base 1296ee20f259. All 4 inline events
    and 4 distinct sidecar links are present once. The referenced sidecars match their
    predecessor bytes.
  evidence_ids:
  - join
  - validator
  target_ids:
  - cmmmech:brucite
- assessment_id: identity
  area: identity
  topic: Grandfathered species and field occurrence
  outcome: supported
  summary: The IMA row establishes species identity. The field data support mineral
    encrustation associated with filaments. They do not prove cell-directed nucleation,
    Mg recovery, or a specific causal organism.
  evidence_ids:
  - ima
  - prony
  target_ids:
  - cmmmech:brucite
- assessment_id: cells
  area: evidence
  topic: Laboratory diatom capsule association
  outcome: supported
  summary: The open abstract supports the cautiously worded association and leaves
    nucleation unresolved. The microscopy and control details below abstract level
    rely on the predecessor review.
  evidence_ids:
  - diatom
  - previous
  target_ids:
  - cmmmech:brucite
findings: []
actions: []
limitations:
- 'Not checked: the closed diatom paper’s sections 2.1, 3.2 and 4.3, Figure 7 axes
  and band labels, strain stock provenance, T1 timing, matched controls and original
  diffraction images. An abstract cannot verify those details.'
- The field observations and culture results address different organisms and systems.
  Neither supplies an isolated yield or demonstrates industrial deployment.
related_reviews:
- repository: CultureBotAI/CMMMech
  review_id: 20261014T083043Z-brucite-round66-independent
  relationship: Predecessor observation of this maintained record. This round assesses
    the combined file.
- repository: CultureBotAI/CMMMech
  review_id: 20261021T125903Z-brucite-issue194-initial-independent
  relationship: Predecessor observation of this maintained record. This round assesses
    the combined file.
- repository: CultureBotAI/CMMMech
  review_id: 20261021T130835Z-brucite-issue194-final-independent
  relationship: Predecessor observation of this maintained record. This round assesses
    the combined file.
```
