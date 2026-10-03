# Source-level verification

## Efficient reading

Search Markdown to identify the relevant pages. Then verify the evidence actually used against the original. A broad prose overview may guide discovery, but a published claim must retain the original population, comparator, endpoint, time point and qualifications. Do not confuse a secondary review's citation with having read the primary study.

For a table, inspect the title, multi-level headers, relevant cells, shared cells and footnotes together. Check whether a footnote changes the population, denominator, measurement method or baseline. For an equation, inspect every required sign, prime, derivative dot, index, branch and initial condition. Plausibility of an equation is not permission to silently repair the printed source.

The October 2026 local stress tests found lost paragraphs, swapped table values, unit errors, unsupported statements and reassigned footnotes. Model escalation repaired some errors and introduced others. Prepared regions improved selected checks but did not remove all association errors. These observations motivate checks; they are not population-wide error rates.

## Difficult-region candidate

1. Render from the original PDF, record PDF page and bounding coordinates, and orient the region upright. Retain enough resolution and all interpretation-critical context. If a full table needs two images, retain shared headers/footnotes and indicate their relationship.
2. Ask for literal transcription only. Preserve visible source inconsistencies, citation markers and page-boundary fragments; mark uncertainty rather than guessing. Do not provide another extraction as a supposed reference answer.
3. Store candidate, source-image hash, model/effort and preparation settings in a separate private attempt directory. Do not overwrite the local extraction or first pass. Record retries and the reason for them.
4. Verify the result against the original; a candidate becomes usable only for the region and claim actually checked. Escalate unresolved ambiguity to a clearer source or the user, not repeated guessing.

Avoid whole-library cloud transcription. Use bounded agent tasks when authorised and beneficial. No API charges or reset credits without the required separate permission. Report exact token usage only if exposed; output length and account-wide quota movement are not per-agent cost measurements.

## Reusable claim records

Keep one JSON record per checked claim in KB `private-literature/verified-claims/<source-sha256>/<claim-id>.json`. Independent files avoid concurrent agents rewriting one shared ledger. Existing project claim ledgers may link to these records. Record only observations actually made:

```json
{
  "source_sha256": "actual SHA-256",
  "source_path": "canonical original path",
  "pdf_page": 6,
  "printed_page": "source page label, if present",
  "region": "Table 2, specified rows, headers and footnotes",
  "claim": "The exact proposition supported or contradicted",
  "value_and_unit": null,
  "population_comparison_timepoint": "Relevant interpretation context",
  "evidence_basis": "original_pdf_visual",
  "support_status": "supported | partial | contradicted | unresolved",
  "checked_by": "actual reviewer/model identity",
  "checked_at": "actual date",
  "limitations": [],
  "used_in": []
}
```

For non-PDF originals, replace PDF-specific locators with stable section/table/figure locators and accurately describe the reading basis. Keep extraction fidelity separate from methodological appraisal: a correctly copied estimate can still come from a weak or inapplicable study. Reuse only if source hash and exact claim/context match. A changed source or materially broadened claim needs a new check.

## Figures

Retain original figure and caption alongside searchable labels. Prefer supplemental tables or deposited data for exact values. If graph digitisation is necessary, make it a separate documented extraction with axis calibration, curve identity, scale, resolution and uncertainty. Mark digitised values as estimates, not author-supplied observations. A language-model description of a graph is not precise underlying data.
