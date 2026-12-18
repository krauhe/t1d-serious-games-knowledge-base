# Physiology evidence closeout — 16 October 2026

This pass addresses residual claim-to-source questions from the 15 October physiology and implementation ledgers. It is a targeted original-source closeout, not a new systematic search, complete manuscript audit or formal study-level risk-of-bias assessment. The canonical sibling `docs/BG-SCIENCE.md` remains the only scientific source edited by this subtask; the parent owns import, build, archive intake and external model review.

## Results and coverage

Seven reports were prioritised: Fisher 2016, DCCT 1993, Perriello 1990 and 1991, Jones 1998, Banarer 2003 and Ostrovski 2020. Original pages were inspected for four reports. Three remain dependent on their previously inspected original abstracts after bounded retrieval attempts. Four source files support six reusable claim records. This denominator is not the full number of outstanding physiological references.

1. **Fisher transition denominator corrected; baseline denominator remains partly unresolved.** Methods and Results report 305 baseline respondents and 224 nine-month respondents. The Results give 52 threshold-crossing participants; 52/224 = 23.2% is an explicitly labelled reviewer calculation replacing the abstract's approximate 20%. Table 2 distinguishes 19% crossing upward among participants initially below the threshold and 29% crossing downward among those initially above. These denominators differ. The original reports 42.1% baseline prevalence, but supplies no category cell counts or sufficient item-missingness information to reconstruct its exact analytic denominator. That percentage remains source-reported, not arithmetically “repaired.” The separately labelled 54.4% nine-month incidence cannot be operationally reconstructed from the published transition table and is not introduced into the canonical synthesis. Recruitment and follow-up limits are now visible beside the claim.
2. **Perriello age/duration interpretation corrected from original Results.** The 1991 abstract compresses the conclusion to duration rather than age. Original Results distinguish an unadjusted duration association (r = −0.72, P < 0.001) and a weaker age association (r = −0.28, P < 0.05). Age did not contribute significantly to the 84-person model including duration and comparable glycated-haemoglobin measurements. The canonical text now separates these analyses and does not infer an age-caused change.
3. **Dawn protocol and mechanism claims checked.** The 1990 source supports the seven-person GH suppression/replacement comparison of hepatic glucose production, within a 12-person set of experiments with two insulin-clamp levels. It does not separately estimate cortisol's contribution. The 1991 original confirms the 114-person retrospective analysis, Harvard IV pump, case definition, 101 cases and distinct peak/nadir versus average-window measures. Its 29-person repeat-night substudy supports reproducibility under the study protocol, not a general estimate for usual daily living. Two inherited opener/limitations sentences that still asserted a stronger cortisol/GH hierarchy were narrowed. Relevant abstract-only labels were replaced with precise original-source locators; Edge and Ostrovski retain their abstract basis.
4. **DCCT retinal endpoint and contrasts verified.** The original 1993 article is present in the retained NIDDK analysis-documentation scan. Methods define a photographic retinal change of at least three steps sustained for at least six months. The 726-person primary-prevention and 715-person secondary-intervention cohorts, 76% (95% CI 62–85) and 54% (39–66) adjusted risk reductions, mean 6.5-year follow-up and increased severe hypoglycaemia are supported by original pages. The prose now specifies the endpoint and cohorts. These remain treatment-group contrasts, not effects per HbA1c percentage point. The annotated errata were checked; their Table 2 corrections concern test footnotes and neuropathy prevalence versus rate, without changing these retinal estimates.

## Original reading boundaries

| Source | Source bytes and actual original inspection | Remaining limit |
|---|---|---|
| Fisher et al. 2016; DOI 10.1016/j.jdiacomp.2016.03.032 | Six-page published original, SHA256 `AE1E20BCD93350F2D59796EF1A5F531B0AF6B136F47616113612F85BF76B2D88`. PDF pp. 2–5, journal pp. 1124–1127: Methods, Results, Tables 1–3, threshold-crossing counts and limitations. Numerical passages and table headers/footnotes inspected as original page images. | No raw category counts; the exact baseline/incidence denominators are not reconstructed. Not a representative population survey or intervention trial. |
| Perriello et al. 1990; DOI 10.1007/BF00586461 | Eight-page original, SHA256 `624AAAB46BE8DBD6647768298393DB2F429E9811F8CDDE00A8598FEB66213B1F`. Targeted Methods p. 53 and Results pp. 55–56, Figures 2–5; Discussion p. 57. Page images checked for group sizes, intervention and hepatic endpoint. | Somatostatin replacement protocol; the GH mechanism for peripheral resistance was not directly tested by this perturbation. No independent cortisol estimate or universal lag/magnitude. |
| Perriello et al. 1991; DOI 10.1007/BF00404020 | Eight-page original, SHA256 `98184F76410343A6B25818F2CE05F764007928756AA281505F57F92564A667AD`. Original page images of Methods/Results, journal pp. 22–25, Figures 1–7: cohort, protocol, definition, timing, correlations, adjusted model and repeat-night study. | Retrospective assembled cohort and small substudies; no universal prevalence or free-living reproducibility. Other substudies were not comprehensively appraised. |
| DCCT 1993 original reprint within 1994 analysis documentation; article DOI 10.1056/NEJM199309303291401 | Full documentation SHA256 `26BE719EB6B293DFCE79B18D9AC21966E2B059ED38248718793AD1982475A1D0`, 174 PDF pages. Document identity/date at PDF p. 3; original article occupies PDF pp. 8–17 (journal pp. 977–986). Relevant title/Methods/Results/Table 2/safety/Discussion inspected visually on PDF pp. 8–14; final reference page 17 and annotated errata pp. 18–19 checked. | The full 174-page statistical supplement was not audited. The article's retinal endpoints and treatment contrast are verified; this does not reappraise every subsequent DCCT/EDIC report. |

These are original-page checks at claim level. Native PDF extraction was used to find passages in the Perriello/Fisher files, not as a substitute for page inspection. The DCCT scan has effectively no useful native article text; relevant original pages were located and read visually. No conversion success or model agreement was treated as scientific verification.

## Access and specific intake

The following exact URLs were retrieved from the local computer with HTTP 200, a PDF signature, matching identity and complete article/document boundaries:

1. [Fisher original](https://diabetesdistress.org/downloads/Fisher%20L%20et%20al,%20Aug%202016.pdf).
2. [Perriello 1990 original](https://link.springer.com/content/pdf/10.1007/BF00586461.pdf).
3. [Perriello 1991 original](https://link.springer.com/content/pdf/10.1007/BF00404020.pdf).
4. [NIDDK/DCCT analysis documentation containing the original 1993 reprint](https://www.ncbi.nlm.nih.gov/projects/gap/cgi-bin/GetPdf.cgi?id=phd000381).

Python's initial certificate checks failed for some routes, and its Springer requests returned short HTML rather than PDFs. Normal Windows `Invoke-WebRequest`, with certificate validation retained, successfully retrieved the three original article PDFs. No certificate bypass or authentication bypass was used. The DCCT download matches the previously preserved scratch file byte-for-byte; its identity/read boundary is now resolved, not a new independent edition.

Private provenance is retained in the task working archive; it is not published with the site:

- `physiology-intake.json`: exact URLs, source paths, hashes, verified identities, recommended canonical basenames and read boundaries for the four files.
- `physiology-verified-claims.json`: six independent claim records with source hash, original page/region, proposition, support status and limitations.
- `retrieval-attempts.json`: Python retrieval attempts; the successful Windows routes and remaining publisher failures are described above and in the intake manifest.
- Original page PNGs remain private scratch evidence. The parent coordinates canonical archiving and archive-runtime status. This subtask did not mutate the shared reading index, wishlist or acquisition register.

## Items that remain open

| Report/question | Actual access result and claim status | Next evidence required |
|---|---|---|
| Jones 1998; PMID 9614256 | Exact publisher PDF route returned local HTTP 403. Existing original abstract supports the stated groups, controlled sleep comparison and reported absence of awakening; no full-text status upgrade. | Lawful original PDF/manuscript to inspect stage/timing, awakenings, exclusions and protocol limitations. |
| Banarer and Cryer 2003; PMID 12716752 | Exact publisher PDF route returned local HTTP 403. Existing abstract-supported population/protocol distinction is retained. | Original Methods, sleep-scoring definition and complete group/within-group comparisons. |
| Ostrovski et al. 2020, online 2019; PMID 31630987 | DOI request reached an HTTP-200 Elsevier redirect page, not an article full text. Bounded title searches did not yield an acquired original. Existing case frequency and IQRs retain their indexed-abstract label. | Full original trial analysis to verify sample-specific denominators, fasting protocol and distribution summaries. |
| Fisher baseline/incidence reconstruction | Full original obtained, but publication does not expose sufficient cell-level information to resolve the analytic denominator. No invented count or interpretation of the 54.4% value. | Author-supplied table/data or a published clarification, obtained through an authorised route. |
| Other earlier physiology gaps | Not re-audited in this focused pass: Edge, menstrual and early-insulin originals; Phelan guideline; longer-term DCCT/EDIC reports; modern device-specific sleep/alarm evidence; quantitative stress mediation and removed substrate/perfusion estimates. | Claim-specific original appraisal as prioritised, rather than blanket closure of the previous wishlist. |

Searches were targeted title/identifier retrieval on 16 October 2026 through the web search interface and original publisher/repository routes. They were not a comprehensive subject update. No author was contacted, subscription acquired, model transcription requested or source access restriction bypassed.

## Canonical provenance and validation

- Before: version `2026-10-15-v1`; SHA256 `E0636FF1BECBB997D719F2B0BE56013DB0FC10B4C460D91D3D4F72C1A0BD0171`; 544565 bytes.
- Initial closeout: version `2026-10-16-v1`; SHA256 `3C329D6F8299F0A1A761C7827EC0CE1083733A7755F403E6818710C27CD96CFC`; 545482 bytes.
- Backup: `work/evidence-closeout-20261016/physiology/BG-SCIENCE.before-evidence-closeout.md` in the chat workspace.
- Nine passage changes plus the version line are recorded verbatim in `physiology-exact-changes.json` in the same directory.
- Source hash matched before write; all 31 explicit anchors, 30 internal chapter targets and 24 implementation footers were preserved. No new external URL was introduced into canonical `BG-SCIENCE.md`.
- No simulator code, generated physiology chapter, shared study/product data, sync, build, commit or publication was changed by this subtask. Parent owns final combined verification.

## Subsequent Opus review and source adjudication

The dusk paragraph now separates an evening glucose/insulin-requirement pattern from a measured hepatic-production mechanism. Perriello (1990) is stated with its separate seven-person lower-infusion and five-person higher-infusion experiments; the latter supports reduced peripheral disposal, while GH suppression/replacement tested the hepatic response rather than the peripheral mechanism. The original pages support retaining that qualified peripheral finding. DCCT provenance now explicitly identifies the annotated original reprint in 1994 analysis documentation. No cell count was inferred from Fisher's rounded percentages.

These three additional replacements followed original-source adjudication, not acceptance of model suggestions as source evidence. Canonical SHA256 after Opus adjudication: `1ed7c98df27f1c28e257f24a2f63bcdd02deddfdc7649d0c25598e8947ce026e`. Version remains `2026-10-16-v1`. Final import, build and validation are recorded in the combined implementation report.

## Subsequent Argon denominator adjudication

The 1991 infusion-profile paragraph now explicitly identifies all 114 participants. Original Figure 1 caption and Methods assign that profile to the full cohort; the separate 101-person dawn-case count is not its denominator. Original journal pp. 22–23 were re-inspected as page images. Final canonical byte SHA256: `18f51ecaf6a4fd953a723f4519845c26ab1cc176440f49220d7d7e9d7b420c65`. The import manifest separately records a normalised-text hash.
