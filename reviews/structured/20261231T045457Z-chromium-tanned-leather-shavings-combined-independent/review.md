# Independent review of the combined Chromium-tanned leather shavings record

- Review: 20261231T045457Z-chromium-tanned-leather-shavings-combined-independent
- Repository: CultureBotAI/CMMMech
- Started UTC: 2026-12-31T04:52:25Z
- Finished UTC: 2026-12-31T04:54:57Z
- Reviewer: Codex (independent)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The junction preserves four history events, four sidecars and the corrected plate locator. Three scientific issues remain in the graph and protein evidence: opposite regulatory signs are grouped under one positive edge, direct PalB cleavage is overstated, and Table 2 results are extended to an unmeasured 4% feed.

## Scope And Provenance

Exact combined leather record, with scientific reassessment of the supplementary attachment, added proteins, mechanism and causal graph against the experimental paper and the reference-strain protein entries.

Selection: One of the five named records with a changed file hash after integration.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 0551fb5c72d81afa9ce958cb8211f3c7fdaa6fd6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| cmmmech:chromium-tanned-leather-shavings | data/records/chromium-tanned-leather-shavings.yaml | maintained | Chromium-tanned leather shavings |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| inspect | passed | True | cmmmech:chromium-tanned-leather-shavings | Captured maintained target and schema hashes at the combined head. |
| join | passed | True | cmmmech:chromium-tanned-leather-shavings | The combined YAML equals the field-by-field reconciliation of the integration main and original draft from their common base 2da10d95a721. All 4 inline events and 4 distinct sidecar links are present once. The referenced sidecars match their predecessor bytes. |
| record | passed | True | cmmmech:chromium-tanned-leather-shavings | One record checked, zero failures. |
| history | passed | True | cmmmech:chromium-tanned-leather-shavings | Repository history validation and append-only comparison passed. |

## Scientific And Domain Assessments

### Reconciliation of the two histories

provenance: supported. Targets: cmmmech:chromium-tanned-leather-shavings.

The combined YAML equals the field-by-field reconciliation of the integration main and original draft from their common base 2da10d95a721. All 4 inline events and 4 distinct sidecar links are present once. The referenced sidecars match their predecessor bytes.

### Feed, controls, measured quantities and recovery

quantity: supported. Targets: cmmmech:chromium-tanned-leather-shavings.

The study is a laboratory exposure of living yeast to wet-blue shavings in a nutrient medium. The corrected attachment documents growth. GC/MS amino acids, protease activity, pH and GFAAS chromium partitioning have different experimental coverage. Nutrients and combined solid fractions limit causal attribution.

### Reference proteome versus experimental strain

graph: concern. Targets: cmmmech:chromium-tanned-leather-shavings.

Each of the four mechanism-level protein objects has one matching counterpart in its intended graph node. The source supports reference-strain identities. A positive edge applied to both proteases misstates the regulatory sign for AXP1.

## Findings

### opposite-signs: One positive edge covers targets with opposite responses

major / open / confirmed; issue key: leather-rim101-target-sign.

The joint XPR2/AXP1 node is the target of positively_regulates. Its own evidence and the reference annotation distinguish induction of the alkaline target from repression of the acid target.

### palb: Direct protease cleavage is expressed as demonstrated

major / open / confirmed; issue key: leather-palb-cleavage-certainty.

The reference entries support a requirement for PalB in RIM101 processing. Direct catalysis by PalB is qualified by inference. The record repeats the stronger statement in the mechanism and graph.

### assay-coverage: Amino acid coverage and deamination exceed the experiment

major / open / confirmed; issue key: leather-amino-acid-feed-and-deamination.

The graph and repeated protein evidence extend soluble amino acid measurements to 4% feed. Table 2 has no such column. The pH and concentration changes also do not independently measure deamination.

## Recommended Actions And Acceptance Checks

### fix-opposite-signs

Represent the targets with separate signed relations, or use a neutral relation and explicitly report both directions.

- Inspect the rendered graph and confirm that AXP1 is never shown as positively regulated by this evidence.
- Keep the reference-strain evidence distinct from IPS21.

### fix-palb

Use the reference annotations’ confidence level for processing and reserve direct cleavage for a qualified explanation.

- Check both copies of Q9HFC8 and the edge description against the FUNCTION and PTM comments.
- Keep the lack of a protein-specific IPS21 assay explicit.

### fix-assay-coverage

State the tested feed levels separately for each endpoint and mark deamination as a proposed explanation.

- Every Table 2 claim is confined to the 0.1% and 1% feeds with the applicable controls.
- The graph and protein examples distinguish observed pH from proposed biochemical causation.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| join | data/records/chromium-tanned-leather-shavings.yaml; Combined 0551fb5c72d81afa9ce958cb8211f3c7fdaa6fd6, integration main a81165edf9408d739b18648514c9372b46ac43f5, original draft 9486e088220a79fb862510ca75c12b219368870b | supports | The combined YAML equals the field-by-field reconciliation of the integration main and original draft from their common base 2da10d95a721. All 4 inline events and 4 distinct sidecar links are present once. The referenced sidecars match their predecessor bytes. |
| validator | data/records/chromium-tanned-leather-shavings.yaml; Record and history validation | supports | Named schema validation and the repository history check passed. |
| paper | DOI:10.1128/spectrum.02749-23; PMC10581069.1, Methods for chromium and amino-acid assays, Results, Table 1, Table 2, Figures 1 and 3, JATS supplementary-material SuF5 | supports | Table 2 reports 48-hour GC/MS totals for the 0.1% and 1% feeds. At 1%, the non-dipeptide totals are 7088.2 ± 19.0 mg/L with yeast and 1589.6 ± 7.9 mg/L in the uninoculated comparison. Protease and pH endpoints cover additional feeds. Table 1 derives its rate from biomass. |
| plate | DOI:10.1128/spectrum.02749-23.SuF5; Supplemental file 4, spectrum.02749-23-s0005.pdf, rendered page 1 | supports | The electronic identifier and physical PDF agree. The 100 mg and 300 mg columns show four plates each. They document plate growth around shavings. |
| cr | DOI:10.1128/spectrum.02749-23; Figure 4, liquid and combined residue bars with 0.1% and 1% wet-blue feed, and corresponding Results prose | partial | The plot places a roughly 10 g/kg liquid value in the 1% uninoculated arm, while the prose associates 10.31 g/kg with 0.1%. Liquid and solid concentrations lack the fraction masses for a recovery yield. |
| proteins | UniProtKB:P09230, Q92389, P78978, Q9HFC8; Reviewed accessions, protein and gene names, taxonomy, proteome, FUNCTION and PTM annotations, release 2026_04 | partial | All four accessions belong to reference proteome UP000001300, taxon 284591. The alkaline and acid proteases have opposite transcriptional responses. PalB is required for processing, while direct cleavage is qualified. The experimental isolate is IPS21. |

## Limits And Additional Notes

- The other four supplemental PDFs and independent correction or retraction indexes were not checked. The inspected JATS had no correction relation.
- The 10.31 g/kg assignment is unresolved. No fraction-mass balance, isolated chromium product or strain-specific protein assay was verified.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261231T045457Z-chromium-tanned-leather-shavings-combined-independent
kind: record
repository: CultureBotAI/CMMMech
title: Independent review of the combined Chromium-tanned leather shavings record
started_at: '2026-12-31T04:52:25Z'
finished_at: '2026-12-31T04:54:57Z'
reviewer:
  identity: Codex
  kind: agent
  model: GPT-6
  independence: independent
  independence_basis: The review team did not author the source records, their earlier
    reviews or the integration. It compared the exact file with both histories and
    evaluated the scientific evidence separately.
skill: .claude/skills/review-record/SKILL.md
completion: completed
verdict: needs_curation
scientific_review: true
summary: 'The junction preserves four history events, four sidecars and the corrected
  plate locator. Three scientific issues remain in the graph and protein evidence:
  opposite regulatory signs are grouped under one positive edge, direct PalB cleavage
  is overstated, and Table 2 results are extended to an unmeasured 4% feed.'
source:
  git_revision: 0551fb5c72d81afa9ce958cb8211f3c7fdaa6fd6
  state: working_tree
  inputs:
  - path: data/records/chromium-tanned-leather-shavings.yaml
    sha256: 78cd28829fd288308807eb95ac9eeb6479e8fb331afade68119d8a37f887de9f
    role: target
  - path: src/cmmmech/schema/cmmmech.yaml
    sha256: 8141cecb3e1abf908515fd86c21da808c6b2d611a83eaaea20da80e2018ed781
    role: context
scope:
  description: Exact combined leather record, with scientific reassessment of the
    supplementary attachment, added proteins, mechanism and causal graph against the
    experimental paper and the reference-strain protein entries.
  selection: One of the five named records with a changed file hash after integration.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - cmmmech:chromium-tanned-leather-shavings
targets:
- target_id: cmmmech:chromium-tanned-leather-shavings
  path: data/records/chromium-tanned-leather-shavings.yaml
  label: Chromium-tanned leather shavings
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/CMMMech
    path: data/records/chromium-tanned-leather-shavings.yaml
    role: maintained record
checks:
- check_id: inspect
  name: inspect
  required: true
  status: passed
  command: .venv/bin/python scripts/record_review.py inspect --targets .temp/review-inputs/chromium-tanned-leather-shavings/targets.yaml
    --input src/cmmmech/schema/cmmmech.yaml
  exit_code: 0
  expected_exit_code: 0
  summary: Captured maintained target and schema hashes at the combined head.
  target_ids:
  - cmmmech:chromium-tanned-leather-shavings
  evidence_ids:
  - join
- check_id: join
  name: join
  required: true
  status: passed
  command: .venv/bin/python .temp/check-join.py chromium-tanned-leather-shavings 577
  exit_code: 0
  expected_exit_code: 0
  summary: The combined YAML equals the field-by-field reconciliation of the integration
    main and original draft from their common base 2da10d95a721. All 4 inline events
    and 4 distinct sidecar links are present once. The referenced sidecars match their
    predecessor bytes.
  target_ids:
  - cmmmech:chromium-tanned-leather-shavings
  evidence_ids:
  - join
- check_id: record
  name: record
  required: true
  status: passed
  command: .venv/bin/cmmmech validate data/records/chromium-tanned-leather-shavings.yaml
    --require-records
  exit_code: 0
  expected_exit_code: 0
  summary: One record checked, zero failures.
  target_ids:
  - cmmmech:chromium-tanned-leather-shavings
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
  - cmmmech:chromium-tanned-leather-shavings
  evidence_ids:
  - validator
evidence:
- evidence_id: join
  kind: record_content
  reference: data/records/chromium-tanned-leather-shavings.yaml
  snapshot_sha256: 78cd28829fd288308807eb95ac9eeb6479e8fb331afade68119d8a37f887de9f
  locator: Combined 0551fb5c72d81afa9ce958cb8211f3c7fdaa6fd6, integration main a81165edf9408d739b18648514c9372b46ac43f5,
    original draft 9486e088220a79fb862510ca75c12b219368870b
  accessed_at: '2026-12-31T04:54:57Z'
  support: supports
  summary: The combined YAML equals the field-by-field reconciliation of the integration
    main and original draft from their common base 2da10d95a721. All 4 inline events
    and 4 distinct sidecar links are present once. The referenced sidecars match their
    predecessor bytes.
- evidence_id: validator
  kind: validation
  reference: data/records/chromium-tanned-leather-shavings.yaml
  locator: Record and history validation
  accessed_at: '2026-12-31T04:54:57Z'
  support: supports
  summary: Named schema validation and the repository history check passed.
- evidence_id: paper
  kind: primary_source
  reference: DOI:10.1128/spectrum.02749-23
  locator: PMC10581069.1, Methods for chromium and amino-acid assays, Results, Table
    1, Table 2, Figures 1 and 3, JATS supplementary-material SuF5
  support: supports
  summary: Table 2 reports 48-hour GC/MS totals for the 0.1% and 1% feeds. At 1%,
    the non-dipeptide totals are 7088.2 ± 19.0 mg/L with yeast and 1589.6 ± 7.9 mg/L
    in the uninoculated comparison. Protease and pH endpoints cover additional feeds.
    Table 1 derives its rate from biomass.
  snapshot_sha256: 1304815be540bbeb3bdbc560790c6962351be1940870bd6bf5f93e53f8925c62
  accessed_at: '2026-12-31T04:54:57Z'
- evidence_id: plate
  kind: primary_source
  reference: DOI:10.1128/spectrum.02749-23.SuF5
  locator: Supplemental file 4, spectrum.02749-23-s0005.pdf, rendered page 1
  support: supports
  summary: The electronic identifier and physical PDF agree. The 100 mg and 300 mg
    columns show four plates each. They document plate growth around shavings.
  snapshot_sha256: 2b9433fec1fae190c1be5aab8e9c6676203906c6a035365cd26bd4e5e5648b8a
  accessed_at: '2026-12-31T04:54:57Z'
- evidence_id: cr
  kind: primary_source
  reference: DOI:10.1128/spectrum.02749-23
  locator: Figure 4, liquid and combined residue bars with 0.1% and 1% wet-blue feed,
    and corresponding Results prose
  support: partial
  summary: The plot places a roughly 10 g/kg liquid value in the 1% uninoculated arm,
    while the prose associates 10.31 g/kg with 0.1%. Liquid and solid concentrations
    lack the fraction masses for a recovery yield.
  snapshot_sha256: fc2f92e1cdc41229a467506da8ff494f2bf763cf55ca651d6f21a24694bdc222
  accessed_at: '2026-12-31T04:54:57Z'
- evidence_id: proteins
  kind: database
  reference: UniProtKB:P09230, Q92389, P78978, Q9HFC8
  locator: Reviewed accessions, protein and gene names, taxonomy, proteome, FUNCTION
    and PTM annotations, release 2026_04
  support: partial
  summary: All four accessions belong to reference proteome UP000001300, taxon 284591.
    The alkaline and acid proteases have opposite transcriptional responses. PalB
    is required for processing, while direct cleavage is qualified. The experimental
    isolate is IPS21.
  snapshot_sha256: 08b588a903e80b5259f34f348801efb1f0c48346f359fc34425bb63cdd2487f7
  accessed_at: '2026-12-31T04:52:59Z'
assessments:
- assessment_id: join
  area: provenance
  topic: Reconciliation of the two histories
  outcome: supported
  summary: The combined YAML equals the field-by-field reconciliation of the integration
    main and original draft from their common base 2da10d95a721. All 4 inline events
    and 4 distinct sidecar links are present once. The referenced sidecars match their
    predecessor bytes.
  evidence_ids:
  - join
  - validator
  target_ids:
  - cmmmech:chromium-tanned-leather-shavings
- assessment_id: experimental
  area: quantity
  topic: Feed, controls, measured quantities and recovery
  outcome: supported
  summary: The study is a laboratory exposure of living yeast to wet-blue shavings
    in a nutrient medium. The corrected attachment documents growth. GC/MS amino acids,
    protease activity, pH and GFAAS chromium partitioning have different experimental
    coverage. Nutrients and combined solid fractions limit causal attribution.
  evidence_ids:
  - paper
  - plate
  - cr
  target_ids:
  - cmmmech:chromium-tanned-leather-shavings
- assessment_id: mapping
  area: graph
  topic: Reference proteome versus experimental strain
  outcome: concern
  summary: Each of the four mechanism-level protein objects has one matching counterpart
    in its intended graph node. The source supports reference-strain identities. A
    positive edge applied to both proteases misstates the regulatory sign for AXP1.
  evidence_ids:
  - proteins
  - paper
  - join
  target_ids:
  - cmmmech:chromium-tanned-leather-shavings
findings:
- finding_id: opposite-signs
  issue_key: leather-rim101-target-sign
  category: graph
  severity: major
  title: One positive edge covers targets with opposite responses
  description: The joint XPR2/AXP1 node is the target of positively_regulates. Its
    own evidence and the reference annotation distinguish induction of the alkaline
    target from repression of the acid target.
  field_paths:
  - causal_graphs[0].edges[0].predicate
  - causal_graphs[0].nodes
  evidence_ids:
  - proteins
  target_ids:
  - cmmmech:chromium-tanned-leather-shavings
  owner_paths:
  - repository: CultureBotAI/CMMMech
    path: data/records/chromium-tanned-leather-shavings.yaml
    role: maintained record
  status: open
  certainty: confirmed
- finding_id: palb
  issue_key: leather-palb-cleavage-certainty
  category: evidence
  severity: major
  title: Direct protease cleavage is expressed as demonstrated
  description: The reference entries support a requirement for PalB in RIM101 processing.
    Direct catalysis by PalB is qualified by inference. The record repeats the stronger
    statement in the mechanism and graph.
  field_paths:
  - mechanisms[0].protein_examples
  - causal_graphs[0].nodes
  - causal_graphs[0].edges[0].description
  evidence_ids:
  - proteins
  target_ids:
  - cmmmech:chromium-tanned-leather-shavings
  owner_paths:
  - repository: CultureBotAI/CMMMech
    path: data/records/chromium-tanned-leather-shavings.yaml
    role: maintained record
  status: open
  certainty: confirmed
- finding_id: assay-coverage
  issue_key: leather-amino-acid-feed-and-deamination
  category: quantity
  severity: major
  title: Amino acid coverage and deamination exceed the experiment
  description: The graph and repeated protein evidence extend soluble amino acid measurements
    to 4% feed. Table 2 has no such column. The pH and concentration changes also
    do not independently measure deamination.
  field_paths:
  - mechanisms[0].protein_examples
  - causal_graphs[0].nodes
  - causal_graphs[0].edges[1].evidence
  - causal_graphs[0].edges[2].relationship
  evidence_ids:
  - paper
  - cr
  target_ids:
  - cmmmech:chromium-tanned-leather-shavings
  owner_paths:
  - repository: CultureBotAI/CMMMech
    path: data/records/chromium-tanned-leather-shavings.yaml
    role: maintained record
  status: open
  certainty: confirmed
actions:
- action_id: fix-opposite-signs
  description: Represent the targets with separate signed relations, or use a neutral
    relation and explicitly report both directions.
  acceptance_checks:
  - Inspect the rendered graph and confirm that AXP1 is never shown as positively
    regulated by this evidence.
  - Keep the reference-strain evidence distinct from IPS21.
  finding_ids:
  - opposite-signs
  target_ids:
  - cmmmech:chromium-tanned-leather-shavings
  owner_paths:
  - repository: CultureBotAI/CMMMech
    path: data/records/chromium-tanned-leather-shavings.yaml
    role: maintained record
- action_id: fix-palb
  description: Use the reference annotations’ confidence level for processing and
    reserve direct cleavage for a qualified explanation.
  acceptance_checks:
  - Check both copies of Q9HFC8 and the edge description against the FUNCTION and
    PTM comments.
  - Keep the lack of a protein-specific IPS21 assay explicit.
  finding_ids:
  - palb
  target_ids:
  - cmmmech:chromium-tanned-leather-shavings
  owner_paths:
  - repository: CultureBotAI/CMMMech
    path: data/records/chromium-tanned-leather-shavings.yaml
    role: maintained record
- action_id: fix-assay-coverage
  description: State the tested feed levels separately for each endpoint and mark
    deamination as a proposed explanation.
  acceptance_checks:
  - Every Table 2 claim is confined to the 0.1% and 1% feeds with the applicable controls.
  - The graph and protein examples distinguish observed pH from proposed biochemical
    causation.
  finding_ids:
  - assay-coverage
  target_ids:
  - cmmmech:chromium-tanned-leather-shavings
  owner_paths:
  - repository: CultureBotAI/CMMMech
    path: data/records/chromium-tanned-leather-shavings.yaml
    role: maintained record
limitations:
- The other four supplemental PDFs and independent correction or retraction indexes
  were not checked. The inspected JATS had no correction relation.
- The 10.31 g/kg assignment is unresolved. No fraction-mass balance, isolated chromium
  product or strain-specific protein assay was verified.
related_reviews:
- repository: CultureBotAI/CMMMech
  review_id: 20261015T052546Z-chromium-tanned-leather-shavings-round88-independent
  relationship: Predecessor observation of this maintained record. This round assesses
    the combined file.
- repository: CultureBotAI/CMMMech
  review_id: 20261021T080333Z-chromium-tanned-leather-shavings-issue303-locator-independent
  relationship: Predecessor observation of this maintained record. This round assesses
    the combined file.
- repository: CultureBotAI/CMMMech
  review_id: 20261110T054200Z-chromium-tanned-leather-shavings-cycle13-stage2-causal-graphs-review
  relationship: Predecessor observation of this maintained record. This round assesses
    the combined file.
- repository: CultureBotAI/CMMMech
  review_id: 20261110T071000Z-chromium-tanned-leather-shavings-cycle13-stage3-protein-examples-review
  relationship: Predecessor observation of this maintained record. This round assesses
    the combined file.
```
