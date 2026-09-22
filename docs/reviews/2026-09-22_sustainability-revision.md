# Sustainability revision: implementation and evidence record

Date: 2026-09-22

Baseline checkpoint supplied by coordinator: `261bdf5`
Scope: three sustainability chapters; authorised implementation, not a new systematic review.

## Outcome

The chapters now distinguish research non-release, point-in-time inaccessibility, non-adoption and documented retirement. H1 (resource burden), H2 (funding and team continuity), H3 (professional familiarity) and H4 (fit) remain explanations to investigate, not established causes. Direct T1D development and clinic-workflow histories are contrasted with explicitly adjacent evidence. Maintenance is presented as preserving a versioned educational intervention through an accountable handover, not as a benefit automatically supplied by open source or AI.

## Coverage and method

All of `knowledge/sustainability/index.qmd`, `why-games-disappear.qmd` and `maintenance-patterns.qmd` were read completely before revision and reviewed after editing. The introduction and integrated discussion were read for hypothesis alignment. AGENTS.md, EDITORIAL-POLICY.md, the local t1d-kb-scientific-review skill and all four routed references were read. The skill's synthesis-first and applicability requirements led to organising the argument around distinguishable transitions and competing explanations, rather than repeating a product catalogue.

The actual targeted search comprises 16 recorded web queries on development histories, clinician familiarity, implementation and retirement. It is recorded in [search-log.json](2026-09-22_sustainability-revision/search-log.json), with candidate dispositions and limits. This is not an exhaustive systematic search or a survival cohort. It does not change historical literature-search cut-offs or product verification dates elsewhere.

The twelve retained sources were checked against relevant full-text passages. [The claim/source ledger](2026-09-22_sustainability-revision/claim-source-ledger.json) records exact chapter lines, reading locations, population/design limits and editorial decisions. Full-text availability does not mean every page, supplement or underlying study was independently reappraised. Unresolved full texts among these twelve retained sources: **0**. Independently verified underlying studies behind the three implementation reviews: **0**; their findings are attributed to those reviews.

## Material decisions and status

| ID | Priority | Location | Decision and status |
|---|---|---|---|
| SUS-01 | Major | `why-games-disappear.qmd:11` | FIXED 2026-09-22: Reinders' 21/23 is a mixed-diabetes research-origin access audit, not a T1D death rate. Non-release, access failure and retirement separated. |
| SUS-02 | Major | `why-games-disappear.qmd:25` | FIXED: MyDiabetic's author-reported multi-semester development and KARLOTTA's pre-appointment workflow add direct histories without inventing causal retirement evidence. |
| SUS-03 | Major | `why-games-disappear.qmd:35` | FIXED: LMIC digital-health workload mechanisms are adjacent evidence, not a cost estimate against static T1D education. |
| SUS-04 | Major | `why-games-disappear.qmd:41` | FIXED: funding horizons, definitions and programme/outcome objects separated; Zurynski's factor counts are not effects, and only eight included studies explicitly reported discontinued programmes. |
| SUS-05 | Major | `why-games-disappear.qmd:49` | FIXED: clinician familiarity is not assumed to cause referral. Adjacent T2D analogue-game findings show positive ratings alongside workflow and facilitation problems. |
| SUS-06 | Major | `maintenance-patterns.qmd:15` | FIXED: open-source permissions, reconstructibility and accountable ownership separated. Proposed practices require independent handover testing. |
| SUS-07 | Major | `maintenance-patterns.qmd:77` | FIXED: Borg's downstream randomised phase has 75 participants; uncertain null findings are not equivalence. Becker's different endpoint and early-2025 tool setting prevent a universal AI benefit claim. |
| SUS-08 | Editorial | `maintenance-patterns.qmd:85` | FIXED: explicit retirement can be a defensible outcome; perpetual availability is not the criterion for every finite research prototype. |
| SUS-09 | Evidence gap | `why-games-disappear.qmd:29` | OPEN: no adequately verified previously released T1D game with a primary-source causal retirement history was established in this bounded search. No such history was invented from a dead link or third-party listing. |

Peripheral Coelho, Midha, Fritz and Smith software statistics/references were removed from the maintenance chapter because they were not needed for its revised argument and were not reappraised in this bounded task. This is not a judgment that those studies are invalid. Quantitative context, competing interpretations, operational tests, the worked meal-scenario example and recurring-resource trade-offs were retained.

## Domain review benchmarks and editorial lessons

1. **Braithwaite et al. (2020):** Methods selection, Results definitions/conceptualisation and full Discussion. The distinction between programme continuation, system outcomes and post-funding observation influenced the question-led opening and H2 section. The benchmark's heterogeneity was retained rather than translating all observation periods into “survival”.
2. **Zurynski et al. (2023):** factor/discontinuation Results and full Discussion, limitations, implications and conclusion. Its context-sensitive account, few discontinued cases and possibility of maintaining ineffective programmes influenced both the non-causal factor language and the explicit-retirement conclusion. The selected table was not inspected completely and is not presented as independently re-extracted.
3. **Reinders et al. (2024):** availability Results and Discussion/limitations/conclusion. Useful separation of access from reported effectiveness, but the revision does not adopt its proposed release/regulatory explanations as measured causes. This is a deliberate critical departure, not stylistic imitation.

## Acquisition and link results

[local-access.json](2026-09-22_sustainability-revision/local-access.json) retains twelve exact locally requested URLs, final destinations, HTTP status, content identity excerpts, sizes and hashes. All returned HTTP 200 with matching article or repository-record identity and no detected challenge. The scholarly destination was inspected, not inferred from a search snippet. The Borg DOI carried a cookie-related query parameter after redirection but returned the matching full article, not an error-only page. The Reinders institutional PDF was accessible locally even though older publisher routes had failed.

Four lawful full-text files were retained under ignored `private-literature/articles/`:

1. `Novak 2024 - MyDiabetic Participatory Development.xml`: additional full-text format of a study already present in a misleadingly named `Koutna 2024 - MyDiabetic Co-design and Feasibility.pdf`. The existing PDF's first page identifies Daniel Novak. The existing file was preserved.
2. `Pappa 2023 - DIA-KARLOTTA Clinical Workflow.xml`.
3. `Stenov 2021 - Analogue Diabetes Game Realist Evaluation.xml`.
4. `Becker 2025 - Early AI Experienced Developer Productivity.pdf`.

Eight other retained citations used existing local full texts. The newly retrieved Reinders PDF was inspected for destination identity but not stored as another duplicate. Source metadata and filenames are not treated as proof of claim support; the separate ledger records what was actually read.

Discovery-only Didget and mySugr Junior retirement leads lacked adequate primary documentation of causal histories; a current bant listing did not establish adoption. These were not used as substantive references. No restricted full text was bypassed.

## Acceptance checks and verification

[coverage-and-checks.json](2026-09-22_sustainability-revision/coverage-and-checks.json) records the eight academic-writing acceptance checks:

1. Argument: pass.
2. Synthesis: pass.
3. Traceability: pass within the explicitly bounded twelve-source appraisal.
4. Critical balance: pass.
5. Applicability: pass.
6. Editorial separation: pass.
7. Density and depth: pass.
8. Usability: partial pending parent integration and rendered-site verification.

The reproducible read-only [check_revision.py](2026-09-22_sustainability-revision/check_revision.py) parsed audit JSON, found all internal file targets and matched every external chapter URL to a locally verified destination. [verification.json](2026-09-22_sustainability-revision/verification.json) retains its output: twelve verified unique external URLs, no unchecked external links and no missing internal files. The `working-hypotheses` and `hypothesis-assessment` anchors were separately confirmed in source. Scoped `git diff --check` passed; Git emitted only line-ending conversion notices.

No build, commit or push was performed. No shared source index, wishlist, navigation, game dataset or integrated discussion was edited. Parent integration must rebuild and check final rendered anchors, tables and navigation; structural checks are not scientific validation.

## Fragments for shared records

**Source register:** 22 September 2026: targeted adoption and maintenance revision. Sixteen web queries investigated T1D development histories, clinic integration, professional familiarity and retirement records. Direct MyDiabetic and KARLOTTA reports and an adjacent T2D analogue-game evaluation were appraised alongside implementation and research-software literature. The revision distinguishes non-release, access failure, non-adoption and retirement; it does not establish a longitudinal T1D-game survival cohort or update all catalogue access dates. Twelve retained sources have relevant inspected full texts and locally verified exact destinations. Audit records: `docs/reviews/2026-09-22_sustainability-revision/`.

**Wishlist:** No new unresolved full-text source is substantively used in these chapters. Do not remove older wishlist entries for sources used elsewhere. Unused historical leads are search dispositions, not missing full texts.

## Abbreviations

AI: artificial intelligence. FAIR4RS: Findable, Accessible, Interoperable and Reusable principles for research software. LMIC: low- and middle-income country. T1D/T2D: type 1/type 2 diabetes.
