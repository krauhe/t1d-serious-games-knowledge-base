# Scientific Content Audit of the T1D Serious Games Knowledge Base

Review date: **3 October 2026**. Audited repository: `040e2aff13c5ffb4df243955400a7f51b1463af5`, with pre-existing uncommitted article-handling changes. **Status: documented chapter and catalogue corrections implemented locally on 3 October; remaining evidence and search gaps listed below.** The findings describe the audit baseline. No simulator code or physiological implementation was changed; nothing was committed or published.

## Correction status — 3 October 2026

1. **✅ FIKSET:** G01–G09, L01–L03, S01–S02, R01 and E02. Game/study records, evidence synthesis, learning chapters, discussion, maintenance hypotheses and the professional-CDS qualification now contain the verified corrections. Historical search and product-availability dates remain unchanged.
2. **P01:** the canonical BG-SCIENCE source has been corrected before synchronisation. Its upstream status is 25 principal findings fixed and two partially resolved (EM04/EM06), plus the SC02 source-depth update. Imported reference chapters preserve those remaining evidence limitations, not a claim of complete source certification.
3. **❌ ÅBEN:** R02, access to the consolidated EU legislation; E01, the missing historical search records and need for a separately dated reproducible search update. Neither can be repaired through prose editing. Further original-source gaps remain identified in the upstream physiology audit.
4. **Verification:** the original audit checks below are historical. Correction-phase build and validation results are recorded separately in `2026-10-03_scientific-content-audit/correction-verification.json`.

## Principal conclusion

The knowledge base does not need another indiscriminate rewrite. Its current learning and sustainability chapters generally distinguish hypotheses from results, adjacent evidence from type 1 diabetes (T1D) evidence, and availability from effectiveness. The highest-value work is now to correct specific study descriptions, integrate newly accessible outcome evidence, and repair the physiological reference at its canonical source.

The new full texts reveal information that earlier abstract-level appraisals could not establish. They also show why adding citations alone would be insufficient: the relevant distinctions concern informants, populations, intervention packages, denominators and analysis—not merely whether a reference is present.

## Findings that should drive the next revision

| Priority | Finding | Required change |
|---|---|---|
| 1 | **Brown/Packy & Marlon: measured self-care was parent-rated.** The full text now supplies instruments and numerical contrasts. | Replace “full text unavailable” statements; identify the five-item parent rating, active entertainment-game comparator, group sizes and uncertainty about outcome-specific missingness. Preserve the nonsignificant knowledge and glycated haemoglobin (HbA1c) results. [G01–G02](2026-10-03_scientific-content-audit/games.md) |
| 1 | **Tako Dojo: the inspected study does not establish a T1D-only cohort or prolonged game exposure.** | Separate 124 participants in the overall model from smaller apparent variable-specific samples; describe 20 minutes of play within supported training, not a longitudinal learning trial. Distinguish described platforms from verified installation. [G04–G06](2026-10-03_scientific-content-audit/games.md) |
| 1 | **The integrated discussion omits a relevant delayed T1D outcome now available in full text.** | Add the Tınmaz and Altundağ trial as a combined game-and-video intervention, with its quality-of-life result and nonsignificant between-group HbA1c result together. [S01](2026-10-03_scientific-content-audit/synthesis.md) |
| 1 | **The AI-maintainability paragraph obscures assignment-to-analysis loss.** | Replace the impression of 75 allocated participants with 225 assigned, 75 valid completers and 72 completion-time observations; do not interpret the null comparison as equivalence. [S02](2026-10-03_scientific-content-audit/synthesis.md) |
| 1 | **The detailed physiological reference inherits the same-day BG-SCIENCE findings.** | Correct the upstream source, import it once, and reconcile detail with the more qualified orientation chapters. These are inherited findings, not a second set of independent errors. [P01](2026-10-03_scientific-content-audit/root-findings.md) |
| 2 | **New learning-science originals allow more precise design questions.** | Add bounded evidence on same-game scaffolding, reward contingencies and player-experience measurement. Do not recast these as demonstrated T1D-game effects. [L01–L03](2026-10-03_scientific-content-audit/learning.md) |
| 2 | **Small catalogue and regulatory qualifications remain.** | Record historical Spanish/French options for Packy & Marlon, improve secondary-source link labels, and add the narrow professional clinical-decision-support qualification in the 2026 FDA guidance. [G03/G08](2026-10-03_scientific-content-audit/games.md), [R01](2026-10-03_scientific-content-audit/root-findings.md) |

These are prioritised revision groups, not a count of independent errors. G01/G09/E02 concern overlapping source-depth updates, G07/S01 concern the same Turkish trial, and P01 reuses the upstream physiology audit. Evidence additions and unresolved access are not classified as false statements.

## What the newly accessible evidence changes

### Game outcomes: informants and comparators matter

In Brown et al. (1997), the self-care rating changed by +0.28 in the game group versus −0.38 in the control group (*p* = .003). Table 1 labels the groups as 31 and 28, but those headings alone do not establish complete observations for every outcome. The result is informative as a **parent-rated behaviour/motivation outcome**, not directly observed self-management competence. The source also documents historical English, Spanish and French versions. See the [original-table appraisal](2026-10-03_scientific-content-audit/games.md).

D'Aprile et al. (2019; online 2017) studied 124 adolescents described as having diabetes, without establishing their diabetes-type composition. Twenty minutes of play followed an introduction within supported training; post-session questionnaires and regression cannot demonstrate improvement from baseline or sustained use. The full article makes the actual activity more describable, but does not turn the study into a controlled learning evaluation. See the [Tako Dojo findings](2026-10-03_scientific-content-audit/games.md).

Tınmaz and Altundağ (2025) randomised 55 children with T1D to additional game-plus-video education or routine nurse education. At six months, mean total Pediatric Quality of Life Inventory diabetes-module scores were 83.10 versus 52.36, with the between-group test reported as *p* < .001. HbA1c was 8.17% versus 8.57%, without a statistically significant between-group difference (*p* = .090). The small, single-centre, bundled intervention and unmatched educational exposure prevent attribution to the game component. Baseline imbalance in one quality-of-life subscale and an inconsistent exclusion total in the flow diagram require explicit appraisal. This is relevant psychosocial evidence missing from the current integrated discussion, not proof of clinical benefit or retained practical skill. See [S01 and its original-page locators](2026-10-03_scientific-content-audit/synthesis.md).

### Learning: more specific mechanisms, not stronger blanket claims

Cai et al. (2022) compared versions of the same game with and without scaffolding across 49 studies, 65 independent samples and 5,906 participants. The pooled effect was *g* = 0.43 (95% confidence interval 0.30–0.56). Its synthesis mixed learning and game-performance outcomes and excluded delayed observations; it cannot establish durable T1D transfer. Deci et al. (1999) separates reward contingencies and post-reward voluntary behaviour from self-reported interest. Vanden Abeele et al. (2020) makes the boundaries of the Player Experience Inventory clearer: it is not a measure of learning, diabetes distress or social relatedness. Together, these sources can improve the proposed measurements and comparisons without inflating the chapter's effectiveness claims. See [L01–L03](2026-10-03_scientific-content-audit/learning.md).

### Sustainability: retain the hypotheses; correct the denominators

The current introduction and discussion appropriately leave comparative development costs, funding-attributed withdrawal and clinician-familiarisation effects unresolved. Reinders' access snapshot is not treated as a product-death rate. Open source and artificial intelligence (AI) assistance remain proposed responses rather than proven solutions.

The specific correction concerns Borg et al. (2026). Only 75 of 225 assigned participants submitted valid second-task solutions, and completion-time analysis used 72 observations. That selection must accompany the reported absence of a clear maintenance difference. A short Java task among completers cannot establish long-term continuity of health software. See [S02 and the supported hypothesis checks](2026-10-03_scientific-content-audit/synthesis.md).

## Regulatory and physiological conclusions

Selected checks support the regulatory chapter's basic structure: intended function precedes risk classification; non-device status differs from enforcement discretion; and the historical EndeavorRx decision supports an endpoint-specific indication rather than games generally. One short addition should describe FDA's narrow 2026 enforcement-discretion case for professional decision support with only one clinically appropriate recommendation. It is not a patient-facing dosing exemption. The current official PDF was retrieved locally and matched the retained version. [FDA (2026), §IV(3)](https://www.fda.gov/media/109618/download).

The consolidated European Medical Device Regulation remains an acquisition gap: both local EUR-Lex attempts returned empty HTTP 202 responses. The original Danish 2017 act does not resolve a later consolidated-version gap. The existing wishlist entry remains open; this review does not offer product-specific legal classification. [Regulatory audit and access log](2026-10-03_scientific-content-audit/root-findings.md).

All 30 detailed physiology chapters match the canonical source under the importer's documented transformations. Consequently, the 27 selected findings from the completed BG-SCIENCE audit also apply where mapped. Priorities include incorrect source identifiers, confusion between population association and individual prediction, T2D evidence placed in T1D context, and stronger causal claims than the original measurements support. Other findings are qualified additions or unresolved support rather than definite errors. The [physiology map](2026-10-03_scientific-content-audit/physiology-map.json) preserves each upstream finding; no physiological code was tested or changed here.

## Coverage and verification

1. **Corpus:** 56 navigable sources plus six editorial/repository documents; two additional catalogue/profile relocation pages; all 46 game records and 23 study records. The 30 mirrored physiology chapters reuse the same-day upstream reading, with exact transfer verification, rather than a fictitious second independent review. See [document coverage](2026-10-03_scientific-content-audit/coverage.json) and [game/study coverage](2026-10-03_scientific-content-audit/games-coverage.json).
2. **Evidence:** targeted original-source checks on 12 distinct research reports across games, learning and sustainability, plus selected official regulatory texts. This is not full verification of every citation. Numerical findings were checked against original page images or original XML/HTML; Markdown extractions were used for discovery. The coordinating reviewer independently spot-checked the pivotal Brown, Tınmaz, Borg and Cai original tables/pages and reviewed the resulting ledgers.
3. **Archive:** 161 indexed PDF records passed the archive's cache/integrity preflight. One known HTML download masquerading as a physiology PDF remains excluded from scientific use. No paid API transcription, token reset or new background service was used. Existing originals were reused; two dated FDA HTML versions were retained. The two consolidated-law retrieval failures are recorded against the existing wishlist gap.
4. **Technical:** validation passed for the structured records, snapshot, print controls and rendered links/assets. All 56 source-page bodies matched their existing rendered HTML. Explorer contained all 46 profiles and 23 study disclosures. The five local audit HTML reports have no broken local links. Browser security policy blocked visual inspection of the local report; no workaround was attempted. These are structural checks, not a fresh browser/PDF visual test or verification of the deployed public site. See the [verification record](2026-10-03_scientific-content-audit/verification.json).
5. **Limits:** no comprehensive literature-search update, fresh product-installation check, full product-price refresh or all-URL revalidation was performed. The inventory contains 660 external URL strings, not 660 verified sources. Missing historical search exports remain a substantive reproducibility limitation; a later search must be dated independently, not backdated to August.

## Revision sequence

1. Correct the canonical physiological reference and import it into the KB; preserve the established source ownership.
2. Update Brown, Tako and the Turkish trial in the study register first, then their game profiles and evidence synthesis. Carry informants, comparators and denominators into the prose.
3. Integrate the Turkish quality-of-life result into the discussion and correct the AI-study participant flow.
4. Add the three bounded learning-source contributions and the short regulatory qualification. Avoid scattering repeated disclaimers through the chapters.
5. Reconcile current appraisal/access fields, preserve historically dated records, regenerate the public-safe site and verify the reading/PDF output. Run a separately scoped, reproducible search update if contemporary completeness is the next objective.

The correction pass has implemented the documented prose/data revisions locally; the status summary above supersedes this original revision sequence. A fresh reproducible search, unresolved source acquisition and any commit/push remain separate actions. Local generation does not publish the changed scientific narrative.

## Detailed evidence records

1. [Games report](2026-10-03_scientific-content-audit/games.md) and [claim ledger](2026-10-03_scientific-content-audit/games-claims.json).
2. [Learning report](2026-10-03_scientific-content-audit/learning.md) and [claim ledger](2026-10-03_scientific-content-audit/learning-claims.json).
3. [Sustainability and synthesis report](2026-10-03_scientific-content-audit/synthesis.md) and [claim ledger](2026-10-03_scientific-content-audit/synthesis-claims.json).
4. [Regulatory, provenance and physiology report](2026-10-03_scientific-content-audit/root-findings.md), [regulatory claims](2026-10-03_scientific-content-audit/regulatory-claims.json) and [local access results](2026-10-03_scientific-content-audit/local-regulatory-access.json).
5. [Source-to-HTML comparison](2026-10-03_scientific-content-audit/render-consistency.json) and [source-integrity check](2026-10-03_scientific-content-audit/source-integrity.json).

## Abbreviations

AI: artificial intelligence. BG: blood glucose. CDS: clinical decision support. FDA: United States Food and Drug Administration. HbA1c: glycated haemoglobin. HTML: HyperText Markup Language. KB: knowledge base. MDR: Medical Device Regulation. PDF: Portable Document Format. T1D/T2D: type 1/type 2 diabetes. XML: Extensible Markup Language. URL: uniform resource locator. Statistical *g* denotes the standardised mean-difference effect measure reported by Cai et al.; a confidence interval describes estimate uncertainty under its analysis assumptions.
