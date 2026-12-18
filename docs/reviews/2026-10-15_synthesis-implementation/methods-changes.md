# Methods and source-register implementation — 15 October 2026

## Scope and completed changes

This implements A01/A02 (honest method and evidence status), A14 (scope decisions) and A15 (count/status drift) within the assigned methods/reference files. It does not alter study/game data, physiological content, build tools or generated editions.

* `methods.qmd`: review type is now a critical narrative synthesis with a structured evidence map and maintained catalogue. Historical irreproducibility, lack of registration/target journal, units of comparison, actual AI-assisted review process, absence of independent human double coding, source-reading depth and synthesis limits are explicit. An external critical review prompted the added statement that formal recoding/appraisal of all 24 reports is incomplete; display summaries derived from canonical fields are not a new scientific reappraisal.
* `coding-manual.md`: operational strata/families, tie-breaking and missingness rules, canonical joins, reviewer inference and assessment proposals, ten-record source-field pilot, and strict outcome-specific interpretation rules are implemented. The pilot was actually read against current source fields; it is not reliability evidence.
* `search-update.*`: four PubMed queries and one ClinicalTrials.gov query were executed and screened. Logs retain exact queries, query translations, counts, API requests, metadata/decision exports and SHA-256 references to raw responses held in the task working archive. Full abstracts, article XML and API response bodies containing substantive text are not republished.
* `references/ELIGIBILITY-DECISIONS.md`: scope for bant, Diabetes Journey and Diactive-1 is resolved at the stated level. Profiling and original outcome appraisal remain separate. bant and eddii follow the same adjacent-support rule; bant's absent full profile is declared a curation gap. The earlier September decisions remain dated historical records.
* `references/SOURCE-INDEX.md`: current review label, actual bounded search, comparison method and dated 53-product/24-report baseline added. The 13/1/10 extraction split is not promoted to completed risk-of-bias work. Historical 46/23 and 18-reference snapshots remain intact.
* `references/PAYWALLED-WISHLIST.md`: known partial appraisals now replace generic unappraised labels only where a prior claim ledger or explicitly cited canonical source-reading statement supports the change. Acquisition dates remain. A new candidate access/appraisal queue separates a failed publisher route from a true paywall and from a retained full original.
* `README.md`: stale 46-game current count removed; review label and bounded-update description aligned with methods. Live catalogue quantities remain derived from data rather than copied into this introduction.

## Search and source boundaries

PubMed: 70 query hits, 61 unique PMIDs, all screened at title/available-abstract level. Decisions: 23 relevant sources, eight review candidates, 13 adjacent candidates, one correction, one linked overview and 15 exclusions. ClinicalTrials.gov: 31 query records screened, plus two direct Diactive follow-ups kept in a separate denominator. No new catalogue record or numerical effect estimate was entered from these searches. The record-level decisions are a triage/full-text queue, not final completed full-text inclusion decisions for all sources.

Diabetes Journey 2022 original JATS was inspected at the programme description to resolve its interactive role-play/game layer. Diactive 2026 body-composition original JATS was inspected for identity, trial relationship and intervention methods. Neither reading was claimed as a complete source or numerical outcome appraisal. Diabetes Journey 2026 result-paper access remained a DOI linking shell and publisher 403; Diactive 2025 original publisher retry also returned 403. The newer T1D gamification review was identified and queued, not appraised in full. Exact routes and response hashes are in `search-update.source-access.json`.

The coordinating reviewer canonically archived the Schmidt 2022 and Muñoz-Pardeza 2026 JATS originals after verifying title, DOI, first author, body and matching SHA-256. Their intake records preserve the scope-only appraisal boundary and unavailable derivative refresh.

The coordinating reviewer separately acquired Habgood/Ainsworth 2011 and Pitchford 2015 original PDFs and checked selected original claims. Source register and wishlist label these as acquired and partly appraised, not wholly unappraised or universally verified. Their private intake metadata records exact identities, hashes and routes.

## Status reconciliation basis

| Group | Recorded source basis reused | Boundary retained |
|---|---|---|
| Brown, D'Aprile, Tınmaz and Hejlesen | 3 October game claim ledger and exact original page locators | Outcome-specific missingness, bundled intervention, observational design, predecessor/product distinctions |
| Cai, Deci, Vanden Abeele | 3 October learning claims L01–L03 | Adjacent contexts, constituent-study overlap, reward endpoint distinctions, psychometric applicability |
| Fisher, Frid, Dalla Man | Transferred physiology ledger EM01, EM02, EM05 | Population, consensus status and version-specific validation |
| Basu, Beck, Boyle | Transferred physiology ledger FS03–FS05 | Conflicting source summaries, prediction uncertainty, historical controls and mechanism inference |
| Dao and Asp | Transferred physiology ledger MA02–03, MA05 | Five-protein source identified but exact original PDF-table appraisal incomplete; healthy small-sample clamp evidence not directly T1D |
| Wilinska | 22 September model-source register plus later acquisition | Original sections/Table 3 previously read; aggregate validation not individual equivalence |
| Bergman | Current canonical model-comparison statement of original methods/selected-results appraisal | Consolidated locator/date ledger still needed before broadening the claim |

These are reconciliations of existing evidence status, not new independent source appraisals by this methods reviewer. Other acquired sources remain pending where no sufficiently specific appraisal record was established.

## Remaining work

A01/A02 are improved at the transparency and operational-method level, **not fully closed as journal-review requirements**. Missing historical records cannot be recreated. A comprehensive prospective search, complete full-text eligibility, related-report/sample linkage, outcome-specific extraction/risk of bias, and any journal-specific reporting standard remain open. No prospective registration or formal independent human duplicate process is claimed.

A14 is resolved for scope rules and the three named identities at the stated level; full candidate profiles, current product access and specified original outcome/correction appraisals remain open. A15's located README/status inconsistencies are corrected. Date-specific old counts are deliberately retained as history; future current displays should remain generated from canonical data.

The parent archive preflight reported that a broader normal refresh was rejected by automatic approval review; the read-only check then found the configured extraction runtime missing. This methods pass did not rerun or bypass that operation. Existing originals and targeted new working copies were readable; derivative refresh is not a condition for the specific original-passage checks performed. It remains unavailable, not silently completed.

## Verification

Local text/data consistency checks validate the declared search denominators, all screening decisions, public-safe exports and relative links. No build, dependency installation, commit or publication was performed by this methods pass. Integration/build validation belongs to the coordinating reviewer. The final review status should keep completed editorial improvements distinct from the outstanding journal-level research work above.
