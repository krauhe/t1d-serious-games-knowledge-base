# Academic review-writing skill and learning-science pilot

Date: 22 September 2026. Scope: the existing KB scientific-review skill and `knowledge/design/learning-science.qmd`. This is a targeted revision, not a whole-base audit or a systematic literature update. The working tree already contained model-chapter and physiology-sync changes; these were preserved. No commit or push was requested for this revision. No parallel agents were used, in accordance with the requested pilot-first sequence.

## Editorial rationale

The previous chapter contained useful numerical findings but repeatedly alternated between a paper summary and a long design recommendation. The revision gives the empirical synthesis a continuous argument: intervention contrast, instructional support, explanation, retention and transfer. One application box retains the causal-learning example and existing original figure. Product inventories and detailed T1D outcome summaries remain in their owning chapters.

The structural benchmarks were Clark et al. (2016), particularly its separation of media and value-added comparisons and its discussion of comparator/assessment limitations, and Dunlosky et al. (2013), particularly its common dimensions of learning conditions, learner characteristics, material and criterion task. These are editorial examples, not a claim that either review establishes current T1D efficacy. Relevant source passages were inspected; their wording and tables were not reproduced.

The skill now routes chapter work to `references/academic-review-writing.md`. It requires a question-led argument, common comparison dimensions, competing explanations, outcome-specific conclusions and a distinct place for original applications. It explicitly rejects both verbose boilerplate and compression that removes scientifically necessary content. It does not impose one chapter template across learning, games, regulation, sustainability and physiology.

## Substantive findings and changes

| ID | Previous weakness | Revision and evidence | Status |
|---|---|---|---|
| LP-01 | Favourable average game effects received more attention than methodological sensitivity. | Wouters Table 4: randomised versus nonrandomised learning estimates and their intervals; Clark comparator-quality restriction. No equivalence claim from the randomised subgroup's nonsignificance. | Fixed, 2026-09-22 |
| LP-02 | Different reviews risked appearing to replicate the same outcome. | Distinguishes media and within-game contrasts, overlapping primary studies, motivation versus broader intrapersonal outcomes. | Fixed, 2026-09-22 |
| LP-03 | Explanation feedback was mostly presented as a feature recommendation. | Adds Butler 2013 Experiment 2's reanswer condition to examine the competing recall/application accounts; preserves the two-day and student-population boundary. | Fixed, 2026-09-22 |
| LP-04 | Retention was discussed without a concrete reversal between acquisition and delayed performance. | Roediger 2006 Experiment 1: five-minute versus one-week results, comparator and denominator; Dunlosky synthesis of retrieval and spacing. | Fixed, 2026-09-22 |
| LP-05 | Transfer was described without the most important cueing limitation. | Butler 2010 Experiment 3 explicitly cued the relevant concept; rephrasing questions did not significantly improve transfer. Distinguishes cued application from spontaneous recognition. | Fixed, 2026-09-22 |
| LP-06 | Repeated original proposals dominated the empirical discussion. | Consolidates the prediction/explanation sequence, delayed probe, confidence assessment and model boundaries into one labelled application box; removes repetitive instructions elsewhere. | Fixed, 2026-09-22 |
| LP-07 | Some broad framing depended on abstract-only or redundant references. | Removes unnecessary Cai/Ericsson framing rather than expanding unverified claims. Hattie/Gris omitted as redundant for this pilot, not rejected. Existing collection/wishlist records preserved. | Fixed within pilot, 2026-09-22 |

## Source coverage and search limits

Seven cited articles have retained full texts: Wouters 2013, Clark 2016, Dunlosky 2013, Shute 2008, Butler 2013, Roediger 2006 and Butler 2010. Pivotal results were read in the original experiments or the cited meta-analysis, not inferred from abstracts. This does not mean that every primary study included in a meta-analysis was independently appraised. Six articles were already in the prior collection; Dunlosky was acquired during the immediately preceding writing-benchmark work on the same date.

The [source records](2026-09-22_learning-pilot/source-records.json) state reading locations, supported claims, source-selection decisions and actual discovery queries. The [local verification log](2026-09-22_learning-pilot/local-verification.json) contains HTTP results, final URLs, document signatures, identity checks and local hashes. Seven exact URLs used in the revised chapter returned HTTP 200 with matching article content: six PDF routes and Clark's Europe PMC XML. The normal Europe PMC page was blocked and two university redirect URLs closed their connections; the chapter uses verified alternatives. The Clark XML link is technically accessible but less convenient to read than a rendered article. No unresolved full-text gap was introduced for a cited source.

Chernikova 2020 and Yang 2021 were discovered as possible extensions but not incorporated into the pilot's conclusions. Later educational research, direct T1D component trials and a comprehensive currency search remain outside this targeted pass. The chapter should not be described as a complete 2026 learning-science review. The historical 24 August search boundary remains unchanged.

## Acceptance checks

These are the assistant's editorial checks, not independent peer review.

| Check | Assessment | Basis |
|---|---|---|
| Argument | Pass | Opening asks about learner capability; conclusion distinguishes instructional processes from the medium. |
| Synthesis | Pass | Shared contrasts and outcomes organise the sections; the prose interprets convergence and differences. |
| Traceability | Pass for the stated pilot | Seven full texts, result locators and explicit claim roles; original applications labelled. Meta-analytic constituent studies not reappraised. |
| Critical balance | Pass | Randomisation/comparator sensitivity, nonsignificant motivation, delayed-performance reversal, explanatory-feedback alternative and transfer cues materially constrain conclusions. |
| Applicability | Pass | Student populations, delay and cueing boundaries visible; no conversion of adjacent learning evidence into measured T1D benefit. |
| Editorial separation | Pass | One application box; no new product inventory; neighbouring chapters linked. |
| Density and depth | Pass, subject to author assessment | Removes repeated design prescriptions but adds mechanisms, contrary findings and quantitative context. Length reduction was not an acceptance criterion. |
| Usability | Partial: structural checks passed; no visual browser inspection | Definitions and glossary added; seven source URLs checked; two tables, one callout, figure embedding, internal links and tablet chapter checked. |

## Verification

The bundled skill-creator validator passed. Its missing PyYAML dependency was installed in an isolated ignored working directory, not added to project dependencies.

1. `tools/build-site.mjs --private-images`: passed; canonical physiology snapshot unchanged; 56 reading chapters and 102 search entries.
2. `tools/build-tablet.mjs`: passed; the private single-file edition includes the revised chapter and embedded original figure, approximately 9.94 MiB.
3. `tools/validate.mjs`: passed; 46 games, 23 study/report records, 59 rendered HTML pages and 55 navigable source pages; existing incomplete appraisals remain labelled.
4. Focused source/render checks: seven distinct chapter citation URLs matched successful local full-text responses; two tables and one application callout rendered; no raw callout syntax; three audit attachments present; tablet anchor `page-knowledge-design-learning-science` contains the revised prose and embedded figure.
5. `git diff --check`: passed; line-ending conversion warnings only.
6. PDF-export structural checks passed as part of validation. No new PDF was generated and no browser/paginated visual inspection was performed. The existing browser security restriction was not bypassed.

The user should assess this pilot before the editorial approach is applied to unrelated chapters. No claim is made that the rest of the knowledge base has been brought to this standard.
