# Whole-base critical-review revision

Started: 22 September 2026. Status: **revision round complete locally; evidence-access and visual-verification limits recorded below**. This record distinguishes corpus inspection, claim verification and implementation. It is not a declaration that every inherited source has been appraised.

## Checkpoint

The user-requested pre-revision checkpoints were committed and pushed to existing `origin/main` branches:

1. Knowledge base: `261bdf59720476d932ba7bd256b940f032a02b00`.
2. T1D Simulator upstream physiology: `af4aff175980a95f85c5b5a69ff0ef03c57993c9` (app/cache version 0.9.125-beta; no simulation-logic change).

KB structural validation passed for 46 games, 23 study/report records, 56 navigable sources and 60 HTML pages. Simulator version history, intended-purpose checks and bilingual text synchronisation passed. These checks do not certify scientific content.

The initial local link audit tested 1,164 unique URLs across source, rendered content and historical audit records: 904 were automatically classified working, 243 restricted and 17 broken. The count is not a content-identity verification count. Manual triage found that most broken URLs belong only to historical acquisition logs; active citations included the Romeres PMC link and Yale Hovorka PDF route. The checker previously misclassified empty 2xx responses as working. This revision adds explicit empty-response and HTTP-202 handling, with eight passing offline regression checks. Historical failed attempts must not be silently rewritten as successes; the final audit and its separate triage are reported below.

## Coverage plan and ownership

| Area | Canonical scope | Current state |
|---|---|---|
| Games and outcome evidence | All 46 game records, 23 study/report records; games chapters and design comparisons | Revisions implemented; nine study reports reappraised against primary full text, four against abstracts, ten retained at inherited depth |
| Learning, mechanisms and evaluation | All design chapters and human factors | Revisions implemented; approved learning pilot preserved and extended with guided inquiry |
| Adoption and sustainability | Three sustainability chapters | Revisions implemented; 12-source ledger includes T1D project histories and adjacent clinician-use evidence |
| Regulatory boundaries | Regulatory chapter | Revised locally; two new full texts; consolidated MDR access remains unresolved |
| Physiology | Upstream BG-SCIENCE sections 1–29, including 10b; physiology index and four orientation chapters | All 30 detailed sections inspected; targeted corrections integrated upstream under v2, including final §§3–4. Primary appraisal varies: §§16, 20 and 21 retain inherited quantitative evidence. No model-code changes. |
| Editorial and source documents | Home, methods, glossary, source index, wishlist, eligibility and navigable historical backlog | Approved home retained; methods chronology compressed; glossary, access gaps and bant screening status updated. Authored physiology audits and selected technical records copied into this repository. |
| Integrated discussion and conclusions | knowledge/discussion.qmd | Revised with 13 sources, direct implementation cases and explicit H1–H4 assessments |
| Rendering and technical verification | Public website, full reading edition, existing PDF controls | Public build and structural checks pass; full network audit completed and triaged. Visual browser/PDF inspection could not be performed in this session. |

Parallel tasks use disjoint write scopes. They are assistant-assisted checks, not independent human reviewers. Substantive used sources must be retained lawfully or entered in the existing wishlist. Original August search claims remain historical; targeted September additions carry their actual date.

## Final synthesis: source-to-claim map

This map documents the revised discussion without duplicating the underlying domain appraisals or their acquisition logs. All 13 cited sources have retained full text; publisher-route access can nevertheless be restricted. Sources introduced in the same-day domain reviews are reused here, not counted as additional independent studies.

| Source | Integrated use | Appraisal record |
|---|---|---|
| Clark et al. (2016) | Enhanced versus standard design, effect 0.34; comparator sensitivity; adjacent education | Initial synthesis ledger and learning-design revision |
| Lazonder and Harmsen (2016) | Guided inquiry: learning d = 0.50; inquiry skills and knowledge are distinct | Learning-design revision; new lawful PDF acquisition |
| Ebrahimpour et al. (2015) | Thirty-child distress trial; repeated versus pointwise results; no technique claim | Games revision and initial synthesis ledger |
| Goyal et al. (2017) | bant: null primary HbA1c comparison versus satisfaction and upload engagement | Learning-design revision; retained full text, current publisher response restricted |
| Yao et al. (2024) | Mixed-diabetes pooled HbA1c −0.09 points, CI crosses zero | Initial synthesis ledger; underlying trials not all reappraised |
| FDA (2022) | Educational-function boundary | Regulatory source review and initial synthesis ledger |
| MDCG (2025) | Intended medical purpose and therapeutic game examples | Regulatory source review; guidance is not the complete legislation |
| FDA (2020) | Historical EndeavorRx decision; endpoint-specific claim | Regulatory revision; new official decision PDF |
| Reinders et al. (2024) | 21/23 research-origin games unavailable; not a death rate | Sustainability revision; institutional PDF successfully retrieved and identity-checked |
| Novak (2024) | Eight semesters of organised development; not tested succession | Games and sustainability revisions |
| Pappa et al. (2023) | KARLOTTA pre-appointment delivery; small pilot, no time-saving estimate | Sustainability revision |
| Stenov et al. (2021) | Positive professional ratings coexist with facilitation/time constraints; adjacent T2D analogue game | Sustainability revision |
| Zurynski et al. (2023) | Reported sustainability factors; only eight discontinued programmes among 124 studies | Sustainability revision and initial synthesis ledger |

The central guided-experimentation hypothesis is retained as a hypothesis. H1 lacks comparative costing; H3 lacks a direct familiarisation/referral test. H2/H4 have relevant project and implementation observations but no quantified causal contribution to T1D-game retirement or uptake. Open source and AI assistance remain proposed responses, not explanations inserted into the hypotheses. The synthesis does not suggest that broad distribution is unique to games or that guidance and experience are substitutes.

## Editorial and technical corrections

1. The methods page now uses one dated update table instead of repeated scope paragraphs. The source index distinguishes historical search claims, the initial synthesis and this later revision.
2. Four existing full-text wishlist entries were updated from the 22 September access attempts; no duplicate entries were introduced. Abstract-only outcome limitations remain visible.
3. The bant trial is explicitly retained as adjacent evidence. Diabetes Journey and Diactive remain unresolved candidates, not fabricated catalogue records.
4. A redundant taxonomy disclaimer was removed; the operational distinction between recall, transfer and designing an investigation remains.
5. New glossary entries cover inquiry, retention, scaffolding, ADHD and TOVA. The home rationale and project purpose were preserved.
6. The external-link classifier now rejects empty successful responses and treats HTTP 202 as uncompleted retrieval. Technical status remains separate from title/authorship and claim support.

## Final integration and remaining evidence work

1. **✅ FIKSET:** the two approved renal/cerebral replacement sections were integrated by root after the agent usage interruption. The Part 2 divider and all other sections were preserved; first-use abbreviations were expanded during the final edit.
2. **✅ FIKSET:** the residual Kwiatek attribution and meal-volume framing, unsupported individual HIIT range, universal protein-threshold row and calibration statement, two overconfident Somogyi headings, and the inaccurate §1 implementation footer were corrected. The active Yale Hovorka link was replaced by its stable DOI with the observed publisher access limitation recorded.
3. **✅ FIKSET:** the detailed reference is imported automatically from BG-SCIENCE v2 into all 30 KB reference chapters. The source/body split and snapshot integrity checks pass. Repeated import boilerplate was reduced to a compact contents/source-version line.
4. **❌ ÅBEN — source appraisal:** the six gastric bibliography conflicts, original-abstract dependencies and lower-priority inherited physiological claims are listed in the domain audits and full-text wishlist. Missing originals do not become verified merely because this revision round is complete. The consolidated MDR remains an access gap.
5. **❌ ÅBEN — separate implementation review:** the model-documentation F01 unit conversion and brain-glycogen injury analogy are read-only observations, recorded in the foundations audit. This revision changed neither model implementation documentation nor simulator code.
6. **Distribution of audit material:** the KB contains authored appraisals, approved replacement drafts and selected short acquisition/verification records. Complete raw metadata and extraction logs remain with their canonical upstream audit. Simulator implementation footers are omitted from the two KB replacement-draft copies; downloaded articles were not copied into publication output.

## Verification

The ordinary public build contains 57 reading sections (56 source pages plus the catalogue), 46 game profiles and 23 linked study/report records. The validator checks 60 rendered HTML pages including the complete reading edition and relocation pages. All 30 physiology chapters are present. The public reading file is self-contained; no new private edition was produced.

Passed: catalogue/study regressions; source navigation and local links; generated HTML headings, markup and assets; the physiology snapshot check; print lifecycle, fallback and anchor checks; reading filters, sorting, profile expansion and sidebar behaviour; external-link classification's eight offline regressions; and whitespace checks. These are structural/interaction checks, not visual browser inspection. Earlier isolated synchronisation tests also covered source changes, dirty generated files, idempotence, failure preservation and offline CI.

The browser surface was blocked during this session. It was not bypassed using another browser or local server. No newly rendered PDF or page-by-page visual approval is claimed. The existing PDF controls are included in the reading edition for user-side printing.

## Final external-link audit — 22 September 2026

The revised checker tested 1,289 unique URLs from this computer: 944 working responses, 285 restricted responses, 28 suspicious responses and 32 broken responses. These counts include publication pages, catalogue records, rendered copies and historical acquisition logs. The command exits with a non-zero status when unresolved responses remain; the network check is **not** reported as an all-links-pass result.

All 32 broken results occur only in review/acquisition records and their generated copies. They include failed full-text API endpoints, old publisher utility links, malformed strings extracted from article headers, and the retired Yale Hovorka route. No broken-classified URL occurs outside these audit records. Historical failures are retained as evidence of unsuccessful routes rather than rewritten.

Ten suspicious URLs occur outside audit records; all returned HTTP 202 without retrievable article content. They represent IEEE COMAPP.2018.8460213; JMIR 33955 (DOI and direct publisher routes), 43574, 49478, 65665, 99345, games.3930, jmir.1923 and mhealth.7336. Publisher access is therefore **not fully verified in this final run**, even where an earlier, independently identified full text was retained. The corresponding source appraisals and wishlist distinguish retained originals from unresolved acquisition. A restricted or incomplete publisher response does not itself invalidate bibliographic identity, but neither is it a working full-text link.

The complete machine-readable results and source-location lists are retained locally in `.validation/external-links-report.json` and its Markdown companion. This final audit does not replace article-level title, population, endpoint and claim checks documented in the domain ledgers.

Final build: 30 imported physiology sections, 72,214 words in the imported reference, and 57 reading sections overall. The self-contained public reading file is 7.94 MiB. Canonical source SHA-256: `92f31ce3fb75fbc70ccc7b854b36baad535d6712076cdb21e18708711f4203eb`. Post-build validation, snapshot integrity, print-control checks, reading-interface checks and `git diff --check` passed.

Publication preparation (22 September 2026): the user authorised committing and pushing both repositories after the completed revision. Raw article excerpts were removed from four public acquisition-log copies; complete originals remain in the ignored local validation directory. Upstream raw extraction and metadata logs are excluded from Git. Bibliographic identifiers, retrieval status, hashes and authored source appraisals are preserved. The simulator publication version is 0.9.126-beta; no physiological calculations were changed.
