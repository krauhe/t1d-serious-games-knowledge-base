# Learning, game design and human-factors revision

Date: 2026-09-22. Status: **implemented locally; source-level checks passed; integrated build and visual QA belong to the parent task**.

This is an authorised parallel revision of knowledge/design/*.qmd and knowledge/human-factors/onboarding-and-accessibility.qmd. The approved learning-science pilot and its audit were inspected and preserved. Other agents' work, global catalogue data, navigation/build code, source index and wishlist were not edited. No commit, push, build, browser workaround or publication was performed.

## Scope and editorial decisions

The local t1d-kb-scientific-review skill, EDITORIAL-POLICY and all routed reference instructions governed the revision. Their academic-writing requirements changed the chapter organisation: a scientific proposition and comparison now precede one consolidated application section, instead of a paper summary followed by repeated developer advice. Scientific English and substantive depth were preserved. All five owned pages and the neighbouring evidence-map/discussion material were inspected before editing.

The published benchmarks were Sailer and Homner's outcome/design comparisons and Johnson et al.'s distinction between health outcomes, user experience and proposed motivational mechanisms. Complete relevant results/discussion sections were inspected; their language and tables were not copied. In particular, Johnson's causal language about bundled reward elements and its outcome/study percentage ambiguity were not adopted. Clark and Dunlosky remain the approved pilot's earlier benchmarks.

The detailed [source appraisal and comparison matrix](2026-09-22_learning-design-revision/source-appraisal.md) contains population, contrast, endpoint, timing, estimate, uncertainty, reading locator, exclusions and actual search queries. It separates current reading from inherited pilot appraisal and does not claim independent reappraisal of every primary study in a meta-analysis.

## Coverage and claim changes

| Owned page | Coverage and substantive revision | Status |
|---|---|---|
| learning-science.qmd | Preserved all approved empirical prose, tables, application figure/callout and seven references. Added a focused inquiry section distinguishing recall, cued transfer, hypothesis testing and generation/planning of an investigation. Lazonder guidance effects separate knowledge and inquiry skills; Krathwohl classifies the intended activity without serving as efficacy evidence. | Fixed/extended2026-09-22 |
| game-mechanisms.qmd | Reorganised around feature→activity→outcome inference; compared full and more rigorous Sailer subsets; distinguished intrinsic/autonomous extrinsic motivation and need satisfaction; contrasted entertainment, broad-health and diabetes-specific SDT findings; connected narrative/progression/social structure to observable participation and capability. Consolidated practical proposals once. | Fixed2026-09-22 |
| evaluation.qmd | Preserved three pivotal study examples and their detailed limitations; developed comparator-specific causal questions, construct validity, independent inquiry, timing, allocation/use distinction, missingness and implementation. Replaced scattered practical checklists with one proposed protocol. Removed unnecessary unacquired PXI/RE-AIM citations. | Fixed2026-09-22 |
| onboarding-and-accessibility.qmd | Synthesised contextual tutorial effects, defaults and differing choice-overload reviews; added concrete Nørlev/Novak co-design comparison with actual participants and decision limits; integrated psychosocial purpose, negotiated family support and access to the educational decision. Consolidated formative testing and safeguards. | Fixed2026-09-22 |
| design/index.qmd | Adjusted descriptions to include inquiry and co-design, removed inaccurate “deliberate practice” navigation wording not represented as a dedicated pilot construct. No global navigation change. | Fixed2026-09-22 |

Important numerical/interpretive decisions:

1. **Sailer behavioural sample count:** abstract k9 versus Table4/body k10. The chapter uses ten with the table locator, and the internal discrepancy is recorded explicitly in the source appraisal. It is not represented as an author-issued correction.
2. **Sailer design sensitivity:** g.49/.36/.25 overall versus .42/.22/.27 in the more rigorous subset; motivation and behavioural intervals include zero. Small subsets and uncertain effects are both considered. Only one delayed post-test prevents treating longer interventions as evidence of retention.
3. **Mathiesen:** retained high risk of bias/low certainty but avoided a blanket “all outcomes null” claim. Longest-follow-up distress uses its actual denominator: four trials,n384,MD−5.31[−11.12,.50], rather than the review-wide6059.
4. **Ebrahimpour:** preserved repeated-measures P=.033 and nonsignificant pointwise contrasts; means2.4→1.45 versus2.5→2.1; parent-rated injection distress remains distinct from general anxiety/diabetes distress.
5. **bant:** primary HbA1c P=.99 coexists with satisfaction34/45 and willingness43/45; upload-defined moderate/high use16/46 and post-allocation subgroup8/5 cannot replace the randomised comparison.
6. **Tutorials/defaults:** retained Foldit660vs510seconds and7vs4levels, added the unfavourable Hello Worlds return signal; corrected defaults58comparisons/55studies distinction. Cross-product complexity is not treated as independently randomised.
7. **Co-design:** Nørlev's four participants and two returning prototype testers, bounded preselected topics and device/language selection are explicit. Novak's alpha12 includes five nondiabetes peers; beta6; phases are not summed as unique participants. Neither study establishes newly diagnosed suitability or a causal effect of co-design.
8. **Inquiry:** added postlearningd.50[.37,.62],n5629,k60; knowledge d.37 versus inquiry skillsd.78 from the appropriate subgroups. A supplied experiment is distinct from an independently designed test; task-product success remains distinct from postlearning.

## Source access, acquisition and index handoff

The [local URL log](2026-09-22_learning-design-revision/local-link-verification.json) records exact requested URLs, actual UTC timestamps, HTTP responses, redirects, bytes, hashes and identity excerpts. It includes all32 distinct external citation destinations used across the owned pages, plus exploratory alternatives and removed old routes. Local retrieval and identity checking are not equated with claim appraisal.

All32 current destinations were attempted locally. Most identify the intended article/standard. Failures are not concealed by successful status codes: Johnson returned a redirect shell; Goyal/Eysenbach returned empty202 responses; Andersen/Dickinson/Battelino/Hoffmann publisher routes returned403; Nørlev's JMIR page returned empty202 and its institutional PDF returned403. Consolidated access notes in the relevant reference sections identify these limitations. Ryan's DOI identifies a subscription article rather than promising a public full text. The relevant local originals were inspected despite these route limitations.

The newly used Lazonder review was acquired from its public University of Groningen repository. The [acquisition log](2026-09-22_learning-design-revision/inquiry-acquisition.json) records status, identity and hash. The retained private PDF is39pages,384719bytes, SHA-25671ffe6a144d307d98f6aeda749e7e93131276784d0e395c13f40ef9ee83f6833. Access for private scholarly use does not authorise redistribution; it remains in the ignored private collection. Krathwohl was already local, and its exact public institutional PDF route was verified. All other sources reused existing originals.

Source-index handoff for parent integration:

1. **Add Lazonder/Harmsen2016** if absent: DOI10.3102/0034654315627366; retained file private-literature/articles/Lazonder 2016 - RW - Inquiry Learning Guidance.pdf; public institutional URL and acquisition hash in the log; supports only the stated educational guidance/inquiry claims.
2. **Correct MyDiabetic metadata when globally coordinated:** the existing file named Koutna2024 is authored solely by Daniel Novak, DOI10.2196/49478. The chapter is corrected; this worker did not rename the collection file or edit the global index.
3. **Wishlist fragment:** no new unresolved full-text dependency was introduced. Retain historical Deci1999,Zhou2020,VandenAbeele2020 and Glasgow1999 entries for other uses, but their unacquired claims are no longer needed in these chapters. Access failures for already retained originals should be classified as link/retrieval issues, not automatically as paywalls.

Actual targeted searches, including rejected mismatched identifiers, are listed verbatim in the source appraisal. No comprehensive search of2025–2026 learning, co-design or psychosocial literature was completed; the chapter revisions must not be advertised as a systematic currency update. The KB's historical search boundary is unchanged.

## Eight academic-writing acceptance checks

These are the revising agent's checks, not independent peer review.

| Check | Assessment | Evidence across owned pages |
|---|---|---|
| Argument | Pass | Learning preserves its capability question and adds inquiry; mechanisms follows feature/activity/outcome; evaluation asks what change is identified; human factors asks whether barriers or educational effort are being removed. Conclusions answer those questions. Index routes them. |
| Synthesis | Pass | Mechanisms compares outcome/design subsets and three SDT evidence domains; human factors compares tutorial explanations, choice-review differences and two co-design processes; evaluation uses three contrasting examples to explain common inference problems. |
| Traceability | Pass within stated reading scope | Pivotal numbers inspected in originals or the cited review, with matrix locators. Source discrepancies are explicit. Pilot evidence remains linked to its prior audit; constituent meta-analysis studies not claimed as reread. |
| Critical balance | Pass | Null primary effects, imprecision, negative tutorial/user-experience findings, selection, bundled interventions and competing mechanisms affect the argument rather than appearing as boilerplate. |
| Applicability | Pass | Educational/entertainment evidence stays adjacent; T1D/T2D SDT care is not relabelled game evidence; new-diagnosis sampling gaps, parent support, task timing and clinical boundaries are concrete. |
| Editorial separation | Pass | One labelled application/protocol section per major chapter; the approved learning callout remains. Product inventories stay in the catalogue/evidence map. Normative communication/accessibility requirements are distinct from tested efficacy. |
| Density and depth | Pass, subject to author judgement | Mechanisms2296→2257words; evaluation2245→2471; human factors2177→2449; pilot2831→3254. Reduction in repeated proposals enabled additional explanatory content rather than arbitrary shortening. Counts include front matter/references. |
| Usability | Partial | Source front matter, table widths, replacement characters and all internal targets checked; every current external destination attempted and access limitations annotated. No build, rendered-page, assistive-technology, browser or paginated visual inspection in this worker scope. |

## Verification and remaining work

1. The scoped source-check script [check_structure.mjs](2026-09-22_learning-design-revision/check_structure.mjs) passed at2026-09-22T09:43:54Z: five pages, valid front matter, consistent tables, no replacement characters, existing internal targets, all current citation URLs represented in the local retrieval log.
2. git diff --check passed for the five pages and worker audit scope; only Git's configured LF/CRLF warnings appeared.
3. Learning-pilot diff contains only the new inquiry section and its two references; the approved analysis, original figure and application sequence are preserved.
4. No browser/local-site workaround was attempted. Parent integration must build/validate the whole concurrent revision and report visual QA honestly.
5. Remaining scientific work is explicit rather than hidden: a complete currency search, direct T1D component experiments, independent psychometric validation and studies in underrepresented newly diagnosed/digitally inexperienced populations were not completed here.

Overall status: **source revision complete in the owned scope; integration/render validation pending in the parent task**.
