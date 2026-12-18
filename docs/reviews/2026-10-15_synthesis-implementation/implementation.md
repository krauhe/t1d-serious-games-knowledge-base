# T1D knowledge base synthesis implementation and review

The revision turns the catalogue into a basis for educational and research decisions: identify the learner and target capability, inspect the activity that could support it, and compare the actual outcome evidence with the intended claim. It also separates onboarding, continued participation, successful completion, retention and transfer. Scientific English is retained throughout the knowledge base.

This is an implemented critical narrative synthesis and structured evidence map. It is not a completed systematic review or a journal submission. The dated source checks and unresolved work below define what the revision supports.

## Implemented changes

* **Comparative synthesis:** the comparison chapter now relates audiences, purposes, activities, teaching mechanisms, evaluation and delivery. Concrete product and trial examples distinguish procedural distress from competence, continuing CGM support from durable learning, and representation from clinical effect. Educator, developer and researcher decision routes explain what the overview can be used for.
* **All 53 catalogue entries:** eight intended-use strata and twelve provisional primary activity families are stored in `data/game-comparisons.json`. Family/use filters, search and detailed assessment proposals join the canonical product and report registers. Proposed assessments are distinct from measures actually administered. Fourteen design assessments were revised to judge a product against its purpose rather than its similarity to a physiological simulator.
* **Onboarding and learning:** the existing learning, game-mechanism and human-factor chapters retain their substantive content while adding first-session reasoning, adaptive entry, useful return and bounded completion. Habgood/Ainsworth and Pitchford supply concrete adjacent evidence with their comparator, support, geography and transfer limits. Kato's treatment-adherence analyses are described with endpoint-specific denominators and results.
* **Methods and sources:** an operational codebook, ten-record consistency pilot, units of analysis, extraction status and reproducible bounded search are documented. The search screened 61 PubMed records and 31 registry records; two exact registry follow-ups have a separate denominator. Newly identified reports remain a source/appraisal queue. No new effect estimate or complete product profile was inferred from an abstract.
* **Physiology:** the identified contradictions, source identities, units, denominators and causal overclaims were revised in the canonical sibling `BG-SCIENCE.md` and imported through the existing synchronization workflow. Detailed mechanisms, original anchors and implementation footers were preserved. Specific unsupported numbers were removed or bounded rather than replaced by model guesses.
* **Data and publication consistency:** all 24 compatibility summaries are derived from construct, instrument, time and denominator fields in the study register. Nørlev's participant/duration description was refined after original-PDF inspection. The importer now rewrites only explicit Markdown chapter anchors; a bare source-article section number cannot silently become a knowledge-base chapter link. Public builds include the cited audit appendices and continue to exclude uncleared images and article originals.

The [coding manual](coding-manual.md), [learning ledger](learning-changes.md), [methods ledger](methods-changes.md), [search record](search-update.md) and [physiology ledger](physiology-changes.md) provide the operational details and original-source reading boundaries.

## External model review and adjudication

The user requested Argon and Opus. Gemini 4 Argon reviewed the implemented synthesis, learning changes, taxonomy and methods. Claude Opus 5.5 High reviewed all changed physiological passages plus the comparative argument and methods. Both were supplied bounded text packets and instructed to review without editing or claiming original-source verification. Flash was not used during this implementation.

Argon's first response reached its output limit. Its completed findings were checked, and a second, completed review of the revised text reported no further blockers within that scope. Changes accepted included clearer current-versus-proposed provenance, aligned strata, explicit incomplete outcome recoding, separate fixed-exposure/adaptive-onboarding experiments and named Habgood comparators. Its proposed Kato interpretation was only partly accepted: original results establish an individual 6MMP effect as well as a combined model; 371 is the post-exclusion study population, not every endpoint's analysed denominator.

Opus identified residual dawn, sleep, stress and AGE inconsistencies and requested targeted source checks. The physiological ledger records the original-source adjudication and resulting corrections. Its additional Nørlev and Koodak requests were checked against original reports. Nørlev's table specifies one and four years of diabetes duration in the two testers; the narrative and canonical study/product summaries now use that concrete information. Koodak's mother-completed distress instrument was confirmed without inferring independent injection competence.

**Review reconciliation status: complete.** Opus’s focused follow-up confirmed all six initial findings resolved. Its remaining AGE-list issue was removed, Jones’s experimental statement was checked, and the Spiegel original established RR autocorrelation rather than the suggested LF/HF measure. No further model call was needed for these source-checked final edits. The [model review record](model-reviews.json) retains model IDs, input/output hashes, completion states and editorial dispositions. Model verdicts concern the supplied text; they are not independent human peer review or original-source verification certificates.

## Status of the prioritized plan

| Plan item | Implemented result | Remaining boundary |
|---|---|---|
| A01 Search reproducibility | Actual bounded query exports, deduplication and individual screening decisions | Historical execution records remain missing; broader prospective retrieval still needed |
| A02 Study appraisal | Extraction depth and incomplete recoding made explicit; construct-labelled summaries derive from the register | Complete outcome-level extraction, related-report linkage and formal risk of bias remain open |
| A03 Glucagon timing | Stimulus-specific, variable response loss replaces universal five-year cutoff | Underlying primary trials not all newly appraised |
| A04 Insulin ratio units | g/U and U/g direction corrected; fasting dawn observation separated from meal dosing | No individual dosing rule inferred |
| A05 Bibliographic identity | Located merged/mismatched identities corrected | Unchanged bibliography was not comprehensively reverified |
| A06 Causal overreach | Stress and seasonal claims narrowed to applicable designs | Causal mediator ranking remains unestablished |
| A07 Quantitative attribution | Illness, sleep and DCCT/EDIC claims narrowed or tied to identified endpoints | Several originals still need complete full-text appraisal |
| A08 Menstrual interpretation | Repeated-cycle designs, specific contrasts and null-versus-equivalence distinguished | No universal phase or dose rule inferred |
| A09 Comparative synthesis | Multi-axis chapter, 53-entry register and useful decision routes | Provisional desk coding; no independent human reliability study |
| A10 Purpose-matched assessment | Simulation-centred criticisms revised in fourteen profiles | No software playtests or comparative effectiveness ranking |
| A11 Outcome summaries | 24 canonical, construct/time/denominator-labelled summaries | Generation is not a new appraisal of all reports |
| A12 Section-link semantics | Only explicit chapter anchors rewritten; source section locators remain text | Bare internal references are intentionally not guessed into hyperlinks |
| A13 Onboarding and transfer | Integrated chapters with concrete adjacent evidence and testable design alternatives | Geography does not establish a causal ranking of educational success |
| A14 Scope and denominators | Shared rules for support/education/adjacent products; named candidate scope resolved | Candidate profiles, version/access checks and original outcomes remain queued |
| A15 Editorial/status drift | Current count/access statements and Somogyi/DKA framing corrected | Dated historical snapshots remain intact |

## Verification and retained limits

Automated source, build, catalogue interaction, scientific regression, print and local-link checks are recorded in the final validation record. A source-to-HTML body comparison guards against omitted chapter material. The browser automation runtime failed during initialization with a Windows sandbox helper error, so this revision does not claim a visual browser inspection. No commit, push or public deployment was requested or performed.

Original reading copies were retained with identity, path and SHA-256 metadata in the private literature intake record. The broader archive-refresh command was rejected by automatic approval review because its default operation could change material beyond this revision; its read-only check then reported that the configured extraction runtime was missing. The revision used existing originals and specifically identified new copies. It did not bypass that rejection or claim derivative/index refresh success.

The highest remaining research priorities are complete source and outcome-level appraisal of the existing reports, full-text/correction checks for the new candidate queue, broader reproducible retrieval, and independent expert methodological review. These are prerequisites for a stronger journal-review claim, not concealed completed steps.
