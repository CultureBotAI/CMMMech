# Independent review of the combined Struvite-(K) record

- Review: 20261231T050403Z-struvite-k-combined-independent
- Repository: CultureBotAI/CMMMech
- Started UTC: 2026-12-31T05:00:58Z
- Finished UTC: 2026-12-31T05:04:03Z
- Reviewer: Codex (independent)
- Completion: partial
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The approved species identifier is correct. The presentation explicitly flags the 85% sidestream product’s cadmium value above its displayed limit. Slide 10’s neighboring Model 3 diffraction panel uses different MgO grades. The record keeps these observations and their denominators separate.

## Scope And Provenance

Changes to the struvite-(K) species identifier and the later author's presentation on the battery-washwater experiment, including the conflicting cadmium statement, nominal MgO grades and experimental arms.

Selection: One of the five named records with a changed file hash after integration.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 0551fb5c72d81afa9ce958cb8211f3c7fdaa6fd6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| cmmmech:struvite-k | data/records/struvite-k.yaml | maintained | Struvite-(K) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| inspect | passed | True | cmmmech:struvite-k | Captured maintained target and schema hashes at the combined head. |
| join | passed | True | cmmmech:struvite-k | The combined YAML equals the field-by-field reconciliation of the integration main and original draft from their common base 2da10d95a721. All 3 inline events and 3 distinct sidecar links are present once. The referenced sidecars match their predecessor bytes. |
| record | passed | True | cmmmech:struvite-k | One record checked, zero failures. |
| history | passed | True | cmmmech:struvite-k | Repository history validation and append-only comparison passed. |

## Scientific And Domain Assessments

### Reconciliation of the two histories

provenance: supported. Targets: cmmmech:struvite-k.

The combined YAML equals the field-by-field reconciliation of the integration main and original draft from their common base 2da10d95a721. All 3 inline events and 3 distinct sidecar links are present once. The referenced sidecars match their predecessor bytes.

### IMA species number and chemistry

identity: supported. Targets: cmmmech:struvite-k.

The new structured identifier matches the dated authority and the potassium species' formula. The record assigns no criticality designation from its constituents.

### Cadmium sample, comparator and units

quantity: supported. Targets: cmmmech:struvite-k.

The slide supports a narrow comparison to its own displayed threshold. The measured sidestream value exceeds 1.5 mg/kg by 0.5 mg/kg. The commercial comparator does not. The table and neighboring diffraction panel have different arm labels.

### Meaning of the presentation

scope: supported. Targets: cmmmech:struvite-k.

The slide deck identifies the same battery study. It is author clarification of laboratory abiotic precipitation and is neither a new replicate nor an independent determination of present-day fertilizer compliance.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| join | data/records/struvite-k.yaml; Combined 0551fb5c72d81afa9ce958cb8211f3c7fdaa6fd6, integration main a81165edf9408d739b18648514c9372b46ac43f5, original draft 3136e05ba3ed9bdbf53d3252d4d22333aff213bb | supports | The combined YAML equals the field-by-field reconciliation of the integration main and original draft from their common base 2da10d95a721. All 3 inline events and 3 distinct sidecar links are present once. The referenced sidecars match their predecessor bytes. |
| validator | data/records/struvite-k.yaml; Record and history validation | supports | Named schema validation and the repository history check passed. |
| ima | https://cnmnc.units.it/files/editor/IMA_Master_List_(2026-09).pdf; September 2026, p. 1 status legend, p. 208 Struvite and Struvite-(K) rows, visually checked | supports | The potassium mineral has formula KMg(PO4)(H2O)6, approval A and species number 2003-048. The neighboring ammonium species is separately grandfathered. |
| handbook | https://www.handbookofmineralogy.org/pdfs/struvite-K.pdf; Single-page Struvite-(K) entry, heading and crystal-data paragraph | supports | The handbook distinguishes the orthorhombic potassium magnesium phosphate hexahydrate from the waste feed and the other precipitated phases. |
| slides | https://www.prizz.fi/media/bio-ja-kiertotalous/bio-ja-kiertotalous-tapahtumat/biostruvi-webinaari-18112025/pesonen-kaliumin-saostaminen-jatevesista-18.11.2025.pdf; Pesonen, 18 November 2025, slides 5, 6, 9 and 10; slide 10 Cd row examined visually in the original table | supports | Slide 5 links the study DOI. Slides 6 and 9 identify the nominal commercial grade as 97%. Slide 10 shows Cd 2 mg/kg in the 85% sidestream column, 0.4 mg/kg in the commercial column and a displayed 1.5 mg/kg limit. Its separate Model 3 diffraction panel explicitly labels 71% sidestream and 97% commercial. |
| prior | 20261021T080353Z-struvite-k-issue309-independent; Article Table 4, section 3.6, p. 10, Model 2 product footnote recorded in predecessor | context_only | The earlier reviewer located the 85% sidestream product in Model 2 and the contradictory blanket wording in section 3.6. The current review independently checked the later presentation only for this comparison. |

## Limits And Additional Notes

- Not checked firsthand this round: the article’s Table 4 footnote and section 3.6. OuluREPO returned HTTP 403 on the single request; its protection was respected. These locators are attributed to the linked predecessor.
- The Gardner synthesis data, Abayie supplement and underlying raw phase refinements were not independently rechecked. Neither this review nor the slide assesses current legal compliance, an isolated phase-specific potassium yield or industrial deployment.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261231T050403Z-struvite-k-combined-independent
kind: record
repository: CultureBotAI/CMMMech
title: Independent review of the combined Struvite-(K) record
started_at: '2026-12-31T05:00:58Z'
finished_at: '2026-12-31T05:04:03Z'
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
summary: The approved species identifier is correct. The presentation explicitly flags
  the 85% sidestream product’s cadmium value above its displayed limit. Slide 10’s
  neighboring Model 3 diffraction panel uses different MgO grades. The record keeps
  these observations and their denominators separate.
source:
  git_revision: 0551fb5c72d81afa9ce958cb8211f3c7fdaa6fd6
  state: working_tree
  inputs:
  - path: data/records/struvite-k.yaml
    sha256: eecf68f3f4b8f2af0870208fceda217e54bee16d6ed0dc8e6f0df36f887dfd19
    role: target
  - path: src/cmmmech/schema/cmmmech.yaml
    sha256: 8141cecb3e1abf908515fd86c21da808c6b2d611a83eaaea20da80e2018ed781
    role: context
scope:
  description: Changes to the struvite-(K) species identifier and the later author's
    presentation on the battery-washwater experiment, including the conflicting cadmium
    statement, nominal MgO grades and experimental arms.
  selection: One of the five named records with a changed file hash after integration.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - cmmmech:struvite-k
targets:
- target_id: cmmmech:struvite-k
  path: data/records/struvite-k.yaml
  label: Struvite-(K)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CMMMech
    path: data/records/struvite-k.yaml
    role: maintained record
checks:
- check_id: inspect
  name: inspect
  required: true
  status: passed
  command: .venv/bin/python scripts/record_review.py inspect --targets .temp/review-inputs/struvite-k/targets.yaml
    --input src/cmmmech/schema/cmmmech.yaml
  exit_code: 0
  expected_exit_code: 0
  summary: Captured maintained target and schema hashes at the combined head.
  target_ids:
  - cmmmech:struvite-k
  evidence_ids:
  - join
- check_id: join
  name: join
  required: true
  status: passed
  command: .venv/bin/python .temp/check-join.py struvite-k 578
  exit_code: 0
  expected_exit_code: 0
  summary: The combined YAML equals the field-by-field reconciliation of the integration
    main and original draft from their common base 2da10d95a721. All 3 inline events
    and 3 distinct sidecar links are present once. The referenced sidecars match their
    predecessor bytes.
  target_ids:
  - cmmmech:struvite-k
  evidence_ids:
  - join
- check_id: record
  name: record
  required: true
  status: passed
  command: .venv/bin/cmmmech validate data/records/struvite-k.yaml --require-records
  exit_code: 0
  expected_exit_code: 0
  summary: One record checked, zero failures.
  target_ids:
  - cmmmech:struvite-k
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
  - cmmmech:struvite-k
  evidence_ids:
  - validator
evidence:
- evidence_id: join
  kind: record_content
  reference: data/records/struvite-k.yaml
  snapshot_sha256: eecf68f3f4b8f2af0870208fceda217e54bee16d6ed0dc8e6f0df36f887dfd19
  locator: Combined 0551fb5c72d81afa9ce958cb8211f3c7fdaa6fd6, integration main a81165edf9408d739b18648514c9372b46ac43f5,
    original draft 3136e05ba3ed9bdbf53d3252d4d22333aff213bb
  accessed_at: '2026-12-31T05:04:03Z'
  support: supports
  summary: The combined YAML equals the field-by-field reconciliation of the integration
    main and original draft from their common base 2da10d95a721. All 3 inline events
    and 3 distinct sidecar links are present once. The referenced sidecars match their
    predecessor bytes.
- evidence_id: validator
  kind: validation
  reference: data/records/struvite-k.yaml
  locator: Record and history validation
  accessed_at: '2026-12-31T05:04:03Z'
  support: supports
  summary: Named schema validation and the repository history check passed.
- evidence_id: ima
  kind: authority
  reference: https://cnmnc.units.it/files/editor/IMA_Master_List_(2026-09).pdf
  locator: September 2026, p. 1 status legend, p. 208 Struvite and Struvite-(K) rows,
    visually checked
  support: supports
  summary: The potassium mineral has formula KMg(PO4)(H2O)6, approval A and species
    number 2003-048. The neighboring ammonium species is separately grandfathered.
  snapshot_sha256: 2257c653491b346669ee5d38c98226a2bddbec0562a3675043730a01ca146973
  accessed_at: '2026-12-31T05:01:53Z'
- evidence_id: handbook
  kind: authority
  reference: https://www.handbookofmineralogy.org/pdfs/struvite-K.pdf
  locator: Single-page Struvite-(K) entry, heading and crystal-data paragraph
  support: supports
  summary: The handbook distinguishes the orthorhombic potassium magnesium phosphate
    hexahydrate from the waste feed and the other precipitated phases.
  snapshot_sha256: 658f9f5dc85c6192ac39a34e53bc0dd9a24bc4dfc2461f15587e1cc321a56e44
  accessed_at: '2026-12-31T05:01:57Z'
- evidence_id: slides
  kind: primary_source
  reference: https://www.prizz.fi/media/bio-ja-kiertotalous/bio-ja-kiertotalous-tapahtumat/biostruvi-webinaari-18112025/pesonen-kaliumin-saostaminen-jatevesista-18.11.2025.pdf
  locator: Pesonen, 18 November 2025, slides 5, 6, 9 and 10; slide 10 Cd row examined
    visually in the original table
  support: supports
  summary: Slide 5 links the study DOI. Slides 6 and 9 identify the nominal commercial
    grade as 97%. Slide 10 shows Cd 2 mg/kg in the 85% sidestream column, 0.4 mg/kg
    in the commercial column and a displayed 1.5 mg/kg limit. Its separate Model 3
    diffraction panel explicitly labels 71% sidestream and 97% commercial.
  snapshot_sha256: 7c2fe81559fcd89d98470376c9007a013ccc2b1cf1ccb49374e785232e00d206
  accessed_at: '2026-12-31T05:01:49Z'
- evidence_id: prior
  kind: prior_review
  reference: 20261021T080353Z-struvite-k-issue309-independent
  locator: Article Table 4, section 3.6, p. 10, Model 2 product footnote recorded
    in predecessor
  support: context_only
  summary: The earlier reviewer located the 85% sidestream product in Model 2 and
    the contradictory blanket wording in section 3.6. The current review independently
    checked the later presentation only for this comparison.
  accessed_at: '2026-12-31T05:04:03Z'
assessments:
- assessment_id: join
  area: provenance
  topic: Reconciliation of the two histories
  outcome: supported
  summary: The combined YAML equals the field-by-field reconciliation of the integration
    main and original draft from their common base 2da10d95a721. All 3 inline events
    and 3 distinct sidecar links are present once. The referenced sidecars match their
    predecessor bytes.
  evidence_ids:
  - join
  - validator
  target_ids:
  - cmmmech:struvite-k
- assessment_id: mineral
  area: identity
  topic: IMA species number and chemistry
  outcome: supported
  summary: The new structured identifier matches the dated authority and the potassium
    species' formula. The record assigns no criticality designation from its constituents.
  evidence_ids:
  - ima
  - handbook
  target_ids:
  - cmmmech:struvite-k
- assessment_id: cadmium
  area: quantity
  topic: Cadmium sample, comparator and units
  outcome: supported
  summary: The slide supports a narrow comparison to its own displayed threshold.
    The measured sidestream value exceeds 1.5 mg/kg by 0.5 mg/kg. The commercial comparator
    does not. The table and neighboring diffraction panel have different arm labels.
  evidence_ids:
  - slides
  - prior
  target_ids:
  - cmmmech:struvite-k
- assessment_id: scope
  area: scope
  topic: Meaning of the presentation
  outcome: supported
  summary: The slide deck identifies the same battery study. It is author clarification
    of laboratory abiotic precipitation and is neither a new replicate nor an independent
    determination of present-day fertilizer compliance.
  evidence_ids:
  - slides
  target_ids:
  - cmmmech:struvite-k
findings: []
actions: []
limitations:
- 'Not checked firsthand this round: the article’s Table 4 footnote and section 3.6.
  OuluREPO returned HTTP 403 on the single request; its protection was respected.
  These locators are attributed to the linked predecessor.'
- The Gardner synthesis data, Abayie supplement and underlying raw phase refinements
  were not independently rechecked. Neither this review nor the slide assesses current
  legal compliance, an isolated phase-specific potassium yield or industrial deployment.
related_reviews:
- repository: CultureBotAI/CMMMech
  review_id: 20261015T063019Z-struvite-k-round89-independent
  relationship: Predecessor observation of this maintained record. This round assesses
    the combined file.
- repository: CultureBotAI/CMMMech
  review_id: 20261021T080353Z-struvite-k-issue309-independent
  relationship: Predecessor observation of this maintained record. This round assesses
    the combined file.
```
