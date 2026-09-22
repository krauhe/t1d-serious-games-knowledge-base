# Regulatory revision: purpose, evidence and lifecycle responsibilities

Date: 22 September 2026. Status: implemented locally; integration/build checks pending. Canonical chapter: `knowledge/regulation/regulatory-boundaries.qmd`.

## Scope and editorial benchmark

The complete existing chapter and its 16 September source record were inspected. This revision preserves its jurisdiction-specific guidance analysis and adds an actual regulatory decision, rather than another hypothetical game list. Largent, Karlawish and Wexler (2024), *BMC Digital Health* 2:41, DOI 10.1186/s44247-024-00098-5, was the writing benchmark. PDF body pages 1–9 were inspected, with particular attention to privacy (pp. 4–5), distinct forms of validation (p. 6), market authorisation (p. 7) and access (p. 8).

Adapted editorial practices: organise questions along the product lifecycle; use a concrete example to explain a regulatory distinction; separate legal qualification, measured benefit and practical adoption. Neither the review's wording nor its figure was reproduced. Its broad descriptions of GDPR consent and human-subject research were not adopted as definitive legal rules. Current legal obligations require primary authority and jurisdiction-specific analysis.

## Material changes

| ID | Finding and action | Evidence/locator | Status |
|---|---|---|---|
| REG-01 | Hypothetical examples repeated nearby cautions. Replaced six rows with four consequential transitions in purpose/function. | Existing FDA 2022 and MDCG 2025 analysis; design interpretations remain hypothetical. | Fixed, 2026-09-22 |
| REG-02 | No actual therapeutic-game decision illustrated the regulated route. Added historical EndeavorRx class II De Novo example, original 8–12-year indication, prescription/adjunct scope and comparator/endpoints. | FDA DEN200026, PDF pp. 1–5. | Fixed, 2026-09-22 |
| REG-03 | Risk of reading regulatory acceptance as broad functional recovery. The example contrasts TOVA API 0.93 versus 0.03, p=.006, with no statistically meaningful difference on seven secondary parental/clinical scales. | Same decision p. 5; indication limitation p. 1. The regulator's review was read, not a new appraisal of the entire clinical dossier. | Fixed, 2026-09-22 |
| REG-04 | Educational framing presented primarily as boundary management. Added distinct questions about data need, evaluation, ethical responsibilities and access; retained uncertainty about developers' actual motives. | Largent pp. 4–8; original T1D applications labelled as design implications. | Fixed, 2026-09-22 |
| REG-05 | Consolidated MDR inaccessible on 16 September. Retried PDF and ELI HTML, both HTTP 202 with empty bodies. Guidance-based scope remains explicit. | `acquisition.json`; no invalid file retained. | Open, 2026-09-22 |

## Search record and source decisions

Targeted web-interface queries executed on 22 September 2026:

1. `site.eur-lex.europa.eu 02017R0745 20260719 medical devices Rule 11 software`
2. `serious games digital therapeutics regulation review medical device regulatory frameworks review 2024 2025`
3. `site.accessdata.fda.gov DEN200026 EndeavorRx decision summary`
4. `site.uscode.house.gov 360j o clinical decision support software`
5. `site.eur-lex.europa.eu 2016 679 article 9 health data article 8 children`
6. `site.edpb.europa.eu "General Data Protection Regulation" filetype:pdf "Article 9"`
7. `site.health.ec.europa.eu "2017/745" "Rule 11" filetype:pdf`
8. `site.hhs.gov health apps not covered HIPAA developers FTC`

Selected additions: FDA's primary decision summary and Largent's lifecycle review. Koller (2025), other broad digital-therapeutic reviews, privacy guidance and news were discovery candidates, not incorporated as evidence. No full review of privacy law or current commercial EndeavorRx status is claimed. The historical game-search cutoff remains unchanged.

The preceding six FDA/MDCG sources remain supported by the [16 September record](2026-09-16_regulatory-sources.md). This pass does not claim a fresh cover-to-cover appraisal of those documents or verification of every amendment.

## New-source acquisition and reading

The [technical log](2026-09-22_regulatory-revision/acquisition.json) records exact URLs, timestamps, HTTP results, hashes and retained files. Its automated “candidate” status does not replace the following manual decisions:

| Source | Retention and identity | Inspected content |
|---|---|---|
| FDA (2020), *De Novo Classification Request for EndeavorRx*, DEN200026 | Local HTTP 200; 16-page PDF, title/device/submission match. SHA-256 `82bdd45b5117268dc4a273dd3368dbda1261416bf2dd1ef18f90381e7404d47e`. | pp. 1–7 read; chapter uses pp. 1–5. Sponsor, indication, class, active-control design, n=348, four weeks, primary result and secondary-result qualification. |
| Largent et al. (2024), DOI 10.1186/s44247-024-00098-5 | Local HTTP 200 HTML and 11-page PDF. Springer appends a cookie-error query but returns the actual complete article, not an interstitial. PDF SHA-256 `c8e836827d391d1744c5a6b7c591abba9714a4c9af38cb0041a5444aa43f2cb1`. | Body pp. 1–9, with cited scope pp. 4–8. Narrative ethical review, not a systematic estimate of regulatory effects. |

Both are retained under ignored `private-literature/articles/`; neither is redistributed with the chapter. No new substantively cited source lacks full text. The existing MDR wishlist entry remains unresolved and has a dated retry note. GDPR and 21 USC 360j retrieval attempts failed; these candidates were not used to introduce new legal assertions and are not presented as inspected legislation.

## Academic-writing acceptance checks

1. **Argument — pass:** medical purpose, evidence and lifecycle responsibility organise the conclusion.
2. **Synthesis — pass:** compares educational and therapeutic functions, jurisdictions and different validation questions.
3. **Traceability — pass for additions, bounded for inherited law:** inspected decision/result locators; retained guidance provenance; direct consolidated-MDR gap remains.
4. **Critical balance — pass:** actual decision's narrow indication and secondary null results constrain the example.
5. **Applicability — pass:** ADHD example is adjacent and historically dated, not T1D efficacy or current product status.
6. **Editorial separation — pass:** law/guidance, specific decision and original design interpretations are distinguishable.
7. **Density/depth — pass:** redundant negative table cells removed; factual example and lifecycle interpretation added.
8. **Usability — pending integration:** links locally retrieved/identity checked; whole-site build and visual verification not performed by this chapter pass.

## Remaining limitations

No formal legal opinion, current indication review of EndeavorRx, assessment of individual T1D products, comprehensive legal update or empirical estimate of regulatory burden. Privacy, child protection and reimbursement remain subjects for separate jurisdiction-specific reviews. These are scope boundaries, not implied exemption from other obligations.
