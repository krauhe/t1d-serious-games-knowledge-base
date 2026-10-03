# Regulatory, provenance and physiology-integration audit

Date: 3 October 2026. Findings describe the original audit baseline. Subsequent authorised local corrections are recorded beneath each item; no commit or publication was performed.

## R01 — Add the narrow 2026 clinician-CDS discretion case (minor; omitted qualification)

**STATUS: ✅ FIKSET (2026-10-03, local).** Added the narrow professional-CDS enforcement-discretion case without extending it to patient dosing or statutory non-device status.

Location: `knowledge/regulation/regulatory-boundaries.qmd:33–37`, individual analysis and clinical decision support. The chapter distinguishes non-device functions, enforcement discretion and active oversight correctly, and correctly excludes patient-facing advice from the professional-user statutory exclusion. Its overview nevertheless says that patient-specific recommendations are within oversight without describing the narrower professional-use policy introduced in the cited January 2026 guidance.

The original FDA guidance, PDF pp. 10–11, says that a specific directive fails criterion 3, but provides an enforcement-discretion policy where only one recommendation is clinically appropriate and the other criteria are met. This does not make the function statutorily non-device. The original pages were read, and p. 11 was inspected visually. The locally fetched current PDF is byte-identical to the retained version (`156bdc583aa71b6997ba327d8d97ade09fd1f76c5999a1214cdbe7c3e03d1eef`).

**Proposal:** add one sentence distinguishing this narrow professional-CDS policy from both the statutory exclusion and patient-facing dosing. Do not apply it to a particular T1D product without analysing the complete function. This is a precision improvement, not a finding that the chapter's fictional-education boundary is wrong. Source: [FDA (2026), Clinical Decision Support Software](https://www.fda.gov/media/109618/download), §IV(3).

## R02 — Direct verification of consolidated EU legislation remains incomplete (known access limitation)

**STATUS: ❌ ÅBEN.** The retrieval limitation remains documented; this correction pass does not substitute the original 2017 text for the later consolidation.

Location: regulatory chapter's scope limits; `references/PAYWALLED-WISHLIST.md`, regulatory source gap. Both ordinary EUR-Lex routes for the 19 July 2026 consolidation again returned HTTP 202 with empty bodies from this computer. These are failed open-access retrievals, not paywalls or evidence that the law is unavailable. The user-supplied Danish original 2017 act is not that consolidation. The existing limitation remains warranted.

Seven other regulatory destinations returned meaningful full text. Five PDFs were byte-identical to retained FDA/MDCG versions; the two FDA HTML pages were inspected for their stated function and QMSR update. The chapter's distinction between software qualification and risk classification, its Rule 11 summary, its endpoint-specific EndeavorRx interpretation, and the February 2026 QMSR date were supported by the selected original passages checked. This does not constitute a product-specific legal opinion or complete legislative review. See `local-regulatory-access.json` and `regulatory-claims.json`.

## P01 — Verified transfer preserves upstream errors as well as evidence (major where the underlying finding is major)

**STATUS: ⚠️ DELVIST (2026-10-03, local).** Canonical BG-SCIENCE corrections precede import. Twenty-five upstream principal findings are fixed; EM04/EM06 retain explicit source gaps after removal or qualification of unsupported estimates. Final import/build checks are recorded in `correction-verification.json`.

Locations: all 30 chapters under `knowledge/physiology/reference/`, especially chapters 5, 12, 15–16, 20, 25–27. The importer check confirms that the KB reference matches the canonical BG-SCIENCE source, with intended exclusions for affiliated-game implementation notes. The raw source hash and LF-normalised hash differ because line endings differ; this is not a content discrepancy.

The completed same-day BG-SCIENCE audit contains 27 selected findings, including bibliographic mismatches, population/endpoint extrapolations, unresolved support and newly usable evidence. These findings carry into the relevant KB reference chapters; they are **not 27 additional errors or independent replications**. Prioritise the wrong Sjöstrand, Englyst and Ceriello links, the HbA1c/time-in-range interpretation, the T2D distress-to-T1D context switch, and the mismatch between observed low-to-high glucose sequences and a demonstrated hormonal rebound. The physiology orientation pages are generally more qualified than parts of the detailed reference: for example, `variability-and-safety.qmd` already makes the temporal-pattern/causal-mechanism distinction. The later repair must therefore reconcile detail with orientation, not weaken the better-qualified summary.

**Proposal:** correct the canonical BG-SCIENCE text first, then use the established import hook and recheck both detailed and orientation chapters. Do not hand-edit the generated reference copies. The companion `physiology-map.json` preserves the upstream identifiers and maps affected sections to KB files. Full original-source checks remain in the upstream audit and shared source-hash claim records; this pass verifies their applicability and transfer, not the entire physiology literature anew.

## E01 — Reproducibility remains a substantive gap, not a prose problem (known major methodological limitation)

**STATUS: ❌ ÅBEN.** No historical records were fabricated or acquisition dates backdated. A separately scoped reproducible search update is still required for contemporary coverage claims.

Locations: `methods.qmd:11–15`; `references/SOURCE-INDEX.md`, search methods and reported forward citations. The missing original search exports, deduplication records and screening decisions are now openly acknowledged. This is appropriate; it does not reconstruct the search. The 18-reference acquisition-status table is explicitly dated August and should not be silently rewritten as an October historical record.

**Proposal:** if the resource is to make comprehensive contemporary coverage claims, perform a separately dated, reproducible search update and retain record-level decisions. Keep the August summary historical. For ordinary reading, place acquisition updates in one current register, without repeating archive mechanics in scientific chapters. A fresh search is a separate work package; this targeted original-source audit has not performed it. No flow diagram or study count should be reverse-engineered from the existing prose.

## E02 — Distinguish newly available evidence from earlier appraisal depth (minor editorial/data consistency)

**STATUS: ✅ FIKSET (2026-10-03, local).** Orientation pages distinguish present acquisition from actual appraisal depth; the source register has a dated addendum. Brown and Tınmaz original outcomes were integrated without promoting unappraised acquired papers to full-text evidence.

Locations: `knowledge/physiology/meals-insulin-exercise.qmd:41,105`, `variability-and-safety.qmd:97`, and the study-specific findings in the games audit. Bell and Fisher are now available in full text, while the chapter sentences describe what was available to the September revision. Those dated statements are historically defensible, but can be read as present access limitations.

**Proposal:** after each new original is appraised, update its current evidence-depth field and supported prose together; retain past retrieval failures in the dated audit rather than within the main scientific argument. Do not change “abstract appraised” to “full text appraised” merely because a file was downloaded. In particular, Brown and Tınmaz provide material new outcome detail; archive acquisition alone is not the correction.

## Structural and rendering checks

The following checks describe the original audit, before correction. See `correction-verification.json` for the subsequent build, importer and regression checks.

The unchanged source-to-reference snapshot check passed. The existing validators passed for 46 games, 23 study records, 56 navigable source pages and 60 rendered HTML pages. An additional non-mutating body comparison reproduced the builder's rendering of all 56 source pages and matched all 56 existing HTML bodies. This checks body consistency, not browser layout, public-server deployment or every external link. No rebuild was necessary; the public-safe/private-image configuration was not changed.

The inventory contains 62 documents: the 56 navigable sources and six editorial/repository documents. The two legacy catalogue/profile relocation pages were additionally inspected by the games reviewer. The inventory's 660 unique external URL strings include repeat destinations and historical references; they are not 660 independently appraised sources. The nine regulatory retrievals are recorded separately from agents' source checks. No all-link revalidation is claimed.
