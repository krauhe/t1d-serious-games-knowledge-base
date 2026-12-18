# Bounded targeted search update — 15 October 2026

This update improves the audit trail for selected evidence gaps. It is not a comprehensive rerun of the inherited search and does not establish that all current T1D games or results have been found. The historical close remains 24 August 2026. Queries were executed at 20:57–21:01 UTC on 15 October 2026 from the local computer; exact request timestamps and URLs are retained in the metadata logs.

## Sources, exact queries and retrieval

PubMed was searched through NCBI E-utilities `esearch` with `db=pubmed`, `retmode=json`, `retmax=200`, and `sort=pub date`. All results were returned for each query; no query reached the cap. Four JSON metadata exports preserving query translations and identifiers but no abstracts are retained as `search-update.PM1.esearch.json` through `search-update.PM4.esearch.json`.

| Query | Exact executed query | Hits |
|---|---|---:|
| PM1 | `("Diabetes Mellitus, Type 1"[Mesh] OR "type 1 diabetes"[Title/Abstract] OR T1D[Title/Abstract]) AND (game*[Title/Abstract] OR gamif*[Title/Abstract] OR "virtual reality"[Title/Abstract]) AND ("2026/08/25"[Date - Entry] : "2026/10/15"[Date - Entry])` | 2 |
| PM2 | `("type 1 diabetes"[Title/Abstract] OR T1D[Title/Abstract]) AND ("serious game"[Title/Abstract] OR gamif*[Title/Abstract]) AND (feasib*[Title/Abstract] OR adheren*[Title/Abstract] OR engagement[Title/Abstract] OR implement*[Title/Abstract] OR null[Title/Abstract])` | 21 |
| PM3 | `diabetes[Title/Abstract] AND (game*[Title/Abstract] OR gamif*[Title/Abstract]) AND (review[Title] OR meta-analysis[Title]) AND ("2024/01/01"[Date - Publication] : "2026/10/15"[Date - Publication])` | 20 |
| PM4 | `diabetes AND (bant[Title/Abstract] OR Diactive[Title/Abstract] OR "Diabetes Journey"[Title/Abstract])` | 27 |

The 70 hits were deduplicated by exact PMID, producing **61 unique records** and nine repeated query hits. Their metadata/abstracts were retrieved in five `efetch` batches. Two preliminary requests used an incorrect endpoint lacking `/eutils/` and returned 404; they yielded no records and were replaced by the correct requests, without changing query results. [Query metadata](search-update.queries.json) and [fetch URLs/hashes](search-update.pubmed-fetch.json) retain the executable request details. Original response bytes, including full XML records, remain in the task's working archive, not the website. SHA-256 fields in the request logs refer to those raw working-archive responses; public JSON exports may be reformatted and are not byte-identical copies. PMID deduplication does not resolve several publications of one trial; such relationships are flagged for appraisal.

ClinicalTrials.gov API v2 was searched with `query.cond=Type 1 Diabetes`, `query.term=game OR gamification OR Diactive OR bant OR "Diabetes Journey"`, `pageSize=100`, `countTotal=true`, `format=json`. It returned **31 records**, no next-page token. [CT1 request/hash](search-update.CT1.query.json) identifies the actual response. Two Diactive records, `NCT06048757` and `NCT07290868`, were then retrieved by exact identifier from primary publications and logged [separately](search-update.registry-followup.json). They are not added to the 31-query denominator. Their absence from the broad query demonstrates a retrieval limitation, not absence of registered research.

Three supplementary web discovery queries were executed: `"Diactive-1" "2025" trial`; `"Diabetes Journey" game diabetes study`; and `"bant" Goyal 2017 randomized trial`. They located primary publisher/PMC routes. Search-engine ranking/results were not exhaustively screened or counted as a systematic database export. Result contents were used only after source-specific identity checks described below.

## Screening and decisions actually completed

The methods reviewer read all 61 titles and available indexed abstracts, plus the brief summaries and intervention descriptions of all 31 registry hits. No independent human second screener, translation or inter-rater statistic was used. The public [PubMed decision export](search-update.pubmed-screening.json) and [registry decision export](search-update.registry-screening.json) provide a reason for each record. They omit abstracts and full response bodies; hashes identify the retained originals.

| PubMed screening disposition | Records | Meaning |
|---|---:|---|
| Retain source | 23 | Relevant original/design/protocol source for existing or candidate interventions; not automatic new inclusion or completed appraisal |
| Review candidate | 8 | Relevant game/T1D review for full appraisal and citation discovery; overlap remains unresolved |
| Adjacent candidate | 13 | Broader condition, population or intervention useful only with a stated relevance boundary |
| Linked correction | 1 | Diabetes Journey corrigendum; content still needs original inspection |
| Linked report | 1 | Diactive thesis/award overview, not a new independent trial |
| Exclude | 15 | No qualifying game intervention, incidental wording, or observational Diactive cohort research rather than app evaluation |

The registry decisions were 15 relevant registry records, five adjacent, two scope-pending, two retained for implementation evidence and seven excluded. Posted results were identified for Diabetes Journey and AIMS T1D, but their result tables were not appraised in this update. No new catalogue entry or effect estimate was added from this search. These counts describe screening work, not the number of independent eligible studies.

## Resolved scope questions and priority follow-up

* **bant:** eligible in the adjacent gamified continuing-support stratum, like other real-data utilities. Its lack of a complete catalogue profile is a curation gap, not a principle excluding all gamified utilities while including eddii. Goyal et al. (2017), PMID 28630037, was already appraised in September. The older pilot, later RCT and T2D bant II development paper must remain distinct. Current product/version/access profiling is still incomplete.
* **Diabetes Journey:** identity and substantive game layer are now resolved. Schmidt et al. (2022), DOI `10.1007/s11423-022-10160-6`, original JATS `Program description`, describes interactive problem-solving role-play, tailored modules and therapist reinforcement. It is eligible as supported gamified education, not a stand-alone physiological simulator. The design/baseline paper (PMID 39986651), its corrigendum (40102083), and 2026 result paper (42176729; DOI `10.1016/j.jpeds.2026.115155`) must be linked to `NCT04404556`. The result paper's DOI returned a linking shell and direct publisher full-text route returned 403. Outcome appraisal remains open; the indexed abstract does not fill the canonical outcome register. The baseline manuscript and indexed abstract also differ in a randomised-count statement, reinforcing the need to inspect the correction before denominator extraction.
* **Diactive-1:** eligible as adjacent gamified physical-activity support. The original 2026 body-composition report (PMID 41854192; DOI `10.1002/jcsm.70257`) was available as full JATS XML. Methods/interventions confirm resistance training, points/levels and glucose-related support. The effects of that package cannot identify the contribution of gamification or educational transfer. It shares trial `NCT06048757` with the protocol and 2025 metabolic/strength report (PMID 40802196). The distinct 2026 scale-up protocol (42666156) concerns version 2 and `NCT07290868`; it is not completed-outcome evidence. Numerical/full methodological appraisal remains open. The 2025 publisher full-text retry returned 403.

The original full-text reading boundaries and exact local access results are in [source-access metadata](search-update.source-access.json). The two JATS originals were subsequently canonically archived with verified identity/body and matching hashes in the private literature collection; working copies remain in the task archive. The current document is not a full source-verification certificate. In particular, the newly accessible Diactive XML was not used to publish numerical table values.

Other priority candidates are the recent T1D gamification review (PMID 42323588), SMARTCLOTH-Odyssey educator acceptability (42789256), Sugar Slay development/need-finding (42388292), and the Lift qualitative experience report (42207974). Existing DiaPed and Tangbao records should be reconciled with located reports and tested versions before increasing report or sample counts. SMARTCLOTH nurse opinions are not adolescent learning outcomes; a forecasting model's accuracy in Sugar Slay is not clinical effectiveness.

## Negative and implementation evidence retained

Two registry records supply concrete failure/continuity observations. `NCT03297762`, a CGM gamification study, is labelled terminated with the sponsor's reason **enrollment challenges**, last posted update 20 April 2020. `NCT05662826`, avatar-based social physical activity, is labelled suspended with **gap in funding**, last posted update 6 August 2025. These are point-in-time sponsor reports retrieved in 2026, not independently established causal explanations or estimates of game-sector failure rates. Neither registry record has posted results in the retrieved response.

Screening also retained the bant primary-versus-exploratory distinction, LUDIDIAB's engagement limitations, and design/qualitative reports describing content mismatch or requests for better pacing. These reports should be appraised at the specific outcome or implementation claim, rather than counted only when positive.

## Remaining limitations and reproducibility checks

PM1 uses entry date, not publication date; PM2/PM4 have no date restriction; PM3 intentionally starts in 2024. This bounded combination is not an optimal or validated sensitivity search. No Embase, CINAHL, ACM, IEEE, comprehensive citation chasing, app-store update or grey-literature census was completed. Screening used available English metadata without an English retrieval filter. Abstracts can omit game layers, adverse findings, subgroup qualifications and reporting corrections. Full-text screening, overlapping-trial linkage, outcome-specific risk of bias and broader review updating remain open.

Acceptance checks completed for the log: all four PubMed counts equal returned identifier counts; the union is 61; every PMID and all 31 registry IDs have a decision; no search reached its cap; two direct registry fetches remain separately identified. [Machine-readable summary](search-update.summary.json) supplies the counts. Rerunning the live APIs may return later indexing/status changes; retained raw responses in `work/search-update` and SHA-256 values preserve this execution's result set without publishing copyrighted article text.
