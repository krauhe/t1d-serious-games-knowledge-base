# Learning, game-design and human-factors scientific audit

Date: 3 October 2026. Repository revision at inspection: `040e2af`; the working tree was already modified by parallel work. The findings below describe the read-only audit at inspection; the subsequent authorised chapter changes are recorded here.

**Implementation status (3 October 2026; local, uncommitted):** L01 ✅ FIKSET (2026-10-03) in `knowledge/design/learning-science.qmd`; L02 ✅ FIKSET (2026-10-03) in `knowledge/design/game-mechanisms.qmd`; L03 ✅ FIKSET (2026-10-03) as a conditional instrument-use caveat in `knowledge/design/evaluation.qmd`. `knowledge/design/index.qmd`, the human-factors chapter and glossary required no alteration. These are targeted evidence/measurement qualifications, not validation of a T1D intervention. New public links were separately checked for destination identity on the local PC; the institutional Cai and PXI pages are bibliographic records, not full text, and the Deci link serves a PDF.

## Scope and method

I read all five assigned navigable source pages completely: `knowledge/design/index.qmd`, `learning-science.qmd`, `game-mechanisms.qmd`, `evaluation.qmd`, and `knowledge/human-factors/onboarding-and-accessibility.qmd`. I also read the relevant glossary entries (learning, evidence and measurement terms), editorial policy, methods, navigation, source index, wishlist, and the 22 September learning pilot/revision records. The September audits had already corrected the key media-versus-instruction contrast, retention/transfer conflation, SDT-to-clinical-effect extrapolation, tutorial overgeneralisation and T1D co-design sample descriptions. I do not relabel those prior corrections as new findings.

The new full texts for Cai et al. (2022), Deci et al. (1999) and Vanden Abeele et al. (2020) were located by hash in the local reading index. I inspected each conversion warning, used its Markdown only to find relevant passages, and checked the cited passages and numerical/table claims against rendered pages of the original PDFs. The article archive had already been checked by the coordinating reviewer; I did not run its updater concurrently. This was a targeted source appraisal, not an independent rescreening of the reviews' constituent studies or a current literature search. At the read-only audit stage, no new external URL had been offered; citation links added during implementation were locally checked as described above. The three originals were already lawfully retained, so no acquisition or wishlist edit was needed.

**Coverage is five of five assigned chapter pages plus relevant glossary entries; original-source verification is limited to three newly supplied papers and the precisely located claims below.** Other inherited citations retain the September reading depth, not new independent verification. The working claim ledger is [`learning-claims.json`](learning-claims.json); reusable source-byte-specific checks are under `private-literature/verified-claims/`.

## Findings

### L01 — Add the newly available same-game scaffolding contrast (minor; new evidence, not a current false claim)

**STATUS:** ✅ FIKSET (2026-10-03; local, uncommitted) in `knowledge/design/learning-science.qmd`.

**Location:** `knowledge/design/learning-science.qmd:31–37`, especially the Clark within-game estimate at line 33; also the evidence-to-activity mapping in `knowledge/design/game-mechanisms.qmd:60–65`.

The existing paragraph correctly says that Clark's enhanced-game category mixes several supports and cannot identify a universal hint design. Cai et al. (2022) now supplies a more directly relevant but still heterogeneous contrast: its eligibility required students playing the same digital game with versus without scaffolding, excluding game-versus-traditional-instruction studies. In the original PDF, methods on pp. 11–12 and Table 2 on p. 19 report 49 studies, 65 independent samples, 5,906 participants and 154 dependent effect sizes; the three-level pooled *g* is 0.43 (95% CI 0.30–0.56). Table 3 on pp. 20–21 does not demonstrate a difference between the seven scaffolding-type categories (*F*(6,147) = 1.79), nor between its knowledge, transfer and in-game-performance outcome categories (*F*(2,151) = 1.89). These are between-study moderator comparisons, not randomised head-to-head comparisons of support types. Delayed-test results were deliberately omitted from the synthesis (p. 12), and its “knowledge” category itself combines acquisition and retention measures. Thus the pooled value is neither a delayed-retention estimate nor a T1D result. Search ended March 2020.

**Proposed correction:** After the Clark comparison, add a short, explicitly adjacent-evidence paragraph reporting Cai's same-game contrast and its 49-study/5,906-participant context, while saying that heterogeneous support types and mixed post-test outcomes prevent a universal hint prescription or durable-transfer inference. Do not combine its pooled estimate numerically with Clark's; overlapping primary studies are possible and were not checked here. This addition would sharpen, not reverse, the present conclusion. The 22 September pilot omitted Cai because only abstract-level support was then available; that access limitation is now resolved.

### L02 — Specify reward contingency and motivation measure before drawing a reward-design implication (minor; new source qualification)

**STATUS:** ✅ FIKSET (2026-10-03; local, uncommitted) in `knowledge/design/game-mechanisms.qmd`.

**Location:** `knowledge/design/game-mechanisms.qmd:26–28,40,68–70`; `knowledge/human-factors/onboarding-and-accessibility.qmd:81`.

The current text appropriately refuses to infer that coins or points cause learning and frames streak pressure as a normative safeguard. The newly retained Deci, Koestner and Ryan (1999) review makes the reward question more testable. Its original abstract (PDF p. 1) separates expected engagement-, completion- and performance-contingent rewards, all of which reduced *free-choice* engagement after reward withdrawal, from positive feedback, which increased it. Its results on PDF p. 12 separate free-choice behaviour from self-reported interest: across reward categories the former was lower (*d* = −0.24, 101 studies), whereas the latter was not clearly different (*d* = 0.04, 84 studies). The review also reports a smaller, imprecise verbal-feedback estimate for children's free-choice behaviour than for college students (p. 12). These results concern interesting target tasks and specific laboratory/classroom reward contingencies, not virtual coins in T1D games or effects on knowledge, clinical behaviour or distress.

**Proposed correction:** In the motivation section, distinguish what a reward is contingent on, whether it is anticipated, and whether the endpoint is activity while rewarded, voluntary return after withdrawal, self-reported interest, or learning. Add Deci as *adjacent* evidence for why a completion or streak count alone is not a motivation measure. Avoid the inverse blanket claim that every score or positive feedback harms intrinsic motivation. For a T1D mechanic, this would motivate an explicit component comparison and post-reward follow-up rather than a no-rewards rule. The September revision intentionally removed Deci because the original was unavailable then; it is available now.

### L03 — Keep a player-experience instrument distinct from SDT relatedness, learning and child/T1D validation (minor; conditional measurement clarification)

**STATUS:** ✅ FIKSET (2026-10-03; local, uncommitted) in `knowledge/design/evaluation.qmd`.

**Location:** `glossary.qmd:101` (PXI), `knowledge/design/evaluation.qmd:14–23,55`, and `knowledge/design/game-mechanisms.qmd:32,40`.

The glossary's statement that PXI measures player experience rather than learning is correct. It can now be made more useful without implying that PXI is validated for every target in the evaluation table. Vanden Abeele et al.'s original Figure 2 on PDF p. 18 separates five functional from five psychosocial constructs; the latter include autonomy and mastery but *not relatedness*. The authors explicitly state on PDF p. 34 that validation involved predominantly young adult men, metric invariance was not found between immediate and delayed-recall datasets, and relatedness/narrative may require additional constructs. These limits matter if the evaluation protocol later nominates PXI for children's T1D play, caregiver interaction or before/after comparison.

**Proposed correction:** Retain PXI as a possible measure of specified player-experience dimensions, but add a one-sentence glossary or evaluation caveat: it is not an assessment of learning, distress or SDT relatedness, and its wording/factor behaviour should be checked in the intended age, language, game and administration context before treating score changes as comparable. This is a conditional gap, not an error in the present chapter: the current evaluation protocol does not prescribe PXI.

## Appraisal and decisions

1. **No critical or definite major contradiction found** in the five assigned pages from these three new originals. The September texts already distinguish theory, adjacent experiments, measured T1D outcomes and proposed design; the three findings concern source-strengthening or an instrument-use boundary.
2. **Do not inflate the new evidence.** Cai's pooled endpoint includes game performance and excludes delayed observations; Deci's intrinsic-motivation outcomes are not educational or clinical outcomes; PXI's validation is not paediatric T1D validation. None authorises a claim that a specific feature improves independent T1D self-management.
3. **Potential next evidence step:** If the chapter is substantively expanded, appraise direct T1D component comparisons and instrument performance in the actual intended age/language groups, and document a dated search. The 22 September records already note that a comprehensive 2025–2026 learning/co-design update was not done. I performed no such search and therefore make no claim that these are the newest or only relevant studies.

## Original-source locators and private provenance

| Source | SHA-256 | Original regions checked | Extraction limitation |
|---|---|---|---|
| Cai et al. (2022), *Effects of Scaffolding in Digital Game-Based Learning on Student's Achievement* | `696864773bf3511129711d31e45f70f9cc3eb28b55b978cfba685c6bbdcd1b87` | PDF pp. 11–12 (eligibility and delayed-test exclusion), 16 (study/sample counts), 19–21 (Tables 2–3) | Table extraction flagged; original page images checked for all values and row/column associations. |
| Deci, Koestner and Ryan (1999), *A Meta-Analytic Review of Experiments Examining the Effects of Extrinsic Rewards on Intrinsic Motivation* | `5ce8f08055206504223e340f73b69f3f3ccac356fffd0803c4270692f9379940` | PDF pp. 1 and 12 (abstract, outcome distinction and age comparison) | Tables elsewhere flagged; only the cited original prose/abstract values are used here. |
| Vanden Abeele et al. (2020), *Development and validation of the player experience inventory* | `f5a9e32b3cb0b3a57878920fbcb3c1a301b28abca3085b8e054fe7ad8212e183` | PDF pp. 18 (Figure 2 constructs) and 34 (limitations) | Figure and limitation prose checked visually; no extracted psychometric table cells reused. |

The original PDFs and claim records are private reading materials and are not published or linked from the public site. No external-link status was reasserted from the September logs.
