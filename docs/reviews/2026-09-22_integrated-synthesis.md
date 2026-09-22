# Working hypotheses and integrated synthesis

Date: 22 September 2026. Status: implemented locally; no commit or publication.

**Subsequent status:** this initial synthesis was included in checkpoint `261bdf59720476d932ba7bd256b940f032a02b00`. Its later same-day revision and public-only build policy are recorded in [the whole-base revision](2026-09-22_whole-base-revision.md). The verification and source counts below describe the initial stage, not the current edition. Reinders' institutional PDF was subsequently retrieved and identity-checked; its earlier failed attempts remain historical observations.

## Scope and decisions

The user requested several explicit working hypotheses, an investigation rather than assumed confirmation, and a final discussion/conclusion returning to the hypotheses and summarising principal findings across the knowledge base. Solutions must not be built into the explanatory hypotheses. Professional familiarity and the difference between potential scale and realised value were specifically requested.

1. **Implemented:** introduction H1–H4 distinguish comparative resource burden, funding/contributor continuity, professional familiarity, and learner/workflow fit. They are original working hypotheses, not prospectively registered or tested causal models.
2. **Implemented:** `knowledge/discussion.qmd` integrates learning, psychosocial outcomes, clinical endpoints, physiology, human factors, regulation, access and continuity. Its hypothesis table links each assessment to a discriminating observation; the conclusion returns to all four.
3. **Implemented:** scaling is discussed separately from development cost. A digital brochure can also have wide distribution. Open source, shared evidence and artificial-intelligence assistance remain candidate responses, not established remedies.
4. **Implemented:** navigation places the synthesis after substantive chapters and before methods/source material. Both `data/navigation.json` and the Quarto configuration include it. The existing builder supplies the site, reading/PDF source and private tablet editions.
5. **Implemented:** the sustainability chapter links to the canonical hypotheses rather than repeating them, and states the professional-familiarity mechanism and its untested status. README wording follows the same structure.

## Source coverage and access

Eight existing full texts were reused. The [source ledger](2026-09-22_integrated-synthesis/source-records.json) records article identity, local file, inspected passages and scope; the [technical log](2026-09-22_integrated-synthesis/local-verification.json) records hashes and local HTTP attempts. Retained full texts were not downloaded again. No cited source lacks a retained full text, so no new wishlist item was needed. Existing gaps elsewhere remain unchanged.

Two bounded source-check agents inspected disjoint evidence sets: game outcomes/access and healthcare/digital-health sustainability. These are assistant checks, not independent human screening. The primary agent inspected the relevant chapters, learning-source extracts and official regulatory passages; a further read-only check of the written synthesis found no material overclaim or circular confirmation.

| Source | Pivotal use and boundary |
|---|---|
| Clark et al. (2016) | Enhanced versus standard games: standardised difference 0.34, 95% confidence interval 0.17–0.51, 20 studies/40 effect sizes. General education, not T1D; mechanisms heterogeneous. |
| Ebrahimpour et al. (2015) | Thirty children; mother-rated injection distress. Repeated-measures result differs from nonsignificant pointwise tests. Exposure was one week, with additional post-exposure assessments; no independent technique or general coping claim. |
| Yao et al. (2024) | Mixed-diabetes pooled HbA1c: seven studies/607 participants, −0.09 percentage points, confidence interval −0.29 to 0.10. No equivalence inference or extrapolation to T1D learning. Underlying trials not reappraised. |
| Reinders et al. (2024) | 21/23 research-origin games unavailable in a mixed-diabetes point-in-time audit; not a disappearance rate or causal account. Printed pp. 7–9 inspected by source-check agent. |
| Zurynski et al. (2023) | Adjacent healthcare sustainability; reported funding, staffing, roles and training factors. Only eight of 124 studies described discontinued programmes. No T1D causal-effect attribution. |
| Kaboré et al. (2022) | Adjacent digital-health workload, training and infrastructure findings in low-/middle-income countries. Does not test brochure costs or clinician familiarity with games. |
| FDA (2022) | General-education examples in Appendix A and intended-function boundary; no individual product determination. |
| MDCG (2025) | Intended purpose and therapeutic interactive examples, sections 2–3; guidance rather than product authorisation. |

Seven selected citation destinations passed local HTTP and identity checks. Reinders' DOI/institutional routes returned access failures or a redirect interstitial; its citation explicitly marks the unverified publisher access. The retained PDF was inspected independently of current link access. Several PMC HTML routes first returned identifiable articles and then challenge pages; selected citations use verified complete-article XML routes instead. These are not described as journal-formatted reading pages. A successful technical match does not substitute for the source appraisal above.

Searches were limited to locating citation routes; actual queries are in the ledger. No comprehensive current-game search, clinician interviews, economic comparison, survival cohort or product playtesting was performed. The existing historical search limitation is retained. A newly surfaced SugarVita trial candidate was not incorporated into this bounded synthesis.

## Claim decisions

1. H1 remains plausible but unquantified against static materials in the appraised sources.
2. H2 has adjacent support for investigating resource and ownership continuity, not an estimated contribution to T1D-game discontinuation.
3. H3 remains untested in the sources appraised here; absence from this set is not a claim that no study exists.
4. H4 has adjacent support concerning workflow and resources; catalogue restrictions do not themselves establish why people decline or stop using a game.
5. Hypotheses can be weakened by observations; planned non-release or retirement is not automatically failure. Insufficient educational value is retained as a competing explanation.

## Verification

1. Private site and tablet builds passed: 57 reading chapters, 103 search entries, approximately 10.00 MiB for the private standalone file. The physiology synchroniser reported the source and generated chapters unchanged.
2. `tools/validate.mjs` passed: 46 game records, 23 study/report records, 56 navigable source pages, 60 rendered HTML pages and 12 private images. Its PDF-export checks are structural, not a new browser-print test.
3. Targeted checks passed for H1–H4, one synthesis chapter per reading edition, placement after maintenance and before methods, the two explicit section anchors and all three audit attachments. The Quarto navigation was updated; the dependency-light builder, not the Quarto executable, was run.
4. `git diff --check` reported no whitespace errors; Git emitted only line-ending conversion warnings.
5. No new PDF, visual inspection or whole-base source revalidation is claimed. No simulator code, physiological source or model implementation was changed by this synthesis task. Earlier uncommitted work was preserved.
