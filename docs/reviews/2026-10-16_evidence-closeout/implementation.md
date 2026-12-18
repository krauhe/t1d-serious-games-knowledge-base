# Evidence completion and critical review — 16 October 2026

This follow-up implements the queued original-source appraisal and candidate profiles after the 15 October synthesis revision. It strengthens the evidence map without claiming a complete systematic review or journal-ready manuscript.

## Implemented scientific work

- **56 catalogue entries and 29 report records.** Diabetes Journey, Diactive-1 and bant add three profiles and five report records, with matched comparison coding. All entries remain `not_playtested`; related reports are not independent trials.
- **Eight existing-report upgrades and three explicit access limitations.** Monster Manor, Food Quiz, the social platform, PAL, Virtual Coach, Sparapani, WST and InsuOnline received substantive source-based updates. Thirteen earlier appraisals were retained. Current extraction snapshot: 24 targeted original-article/thesis records, two registry-based outcome extractions, one abstract and two unresolved full-text extractions. These are not formal risk-of-bias ratings.
- **Evidence synthesis now uses the new material.** It distinguishes immediate from delayed performance, satisfaction from clinical change, measured events from ascertainment limits, and exercise/programme effects from isolated app or game mechanisms. InsuOnline protocol/report changes, Virtual Coach's inconsistent table means, WST delivery burden, bant's unfavourable secondary finding and candidate missing-data boundaries are retained.
- **Physiology corrected in its canonical source.** Four originals support targeted Fisher, Perriello and DCCT checks. The source-specific denominator, mechanism and provenance qualifications are documented in the physiology report; three prioritised originals remain inaccessible.
- **Single-source catalogue summaries.** Report citation, design, sample description, limitations and construct-labelled outcomes are derived from canonical study records, preventing older synopsis fields from contradicting new appraisals.

## Critical reviews and adjudication

Google Gemini Argon and Claude Opus reviewed the same user-approved packet of our assessments and physiology prose. No full-text articles or credentials were included. Review suggestions were checked against the relevant originals; speculative endpoint counts and a reconstructed Fisher baseline count were not adopted. The reviews do not constitute independent human peer review, and neither model reviewed the entire final site. See [review dispositions](model-reviews.json), [Argon report](argon-review.md) and [Opus report](opus-review.md).

The initial expanded Argon export was rejected by automatic approval review. It was not executed. The completed Argon request used only the exact packet already authorised for both models, matching the Opus input text hash.

## Local literature archive

Moved-path verification restored 165 existing reading entries without rewriting their scientific text or historical intake metadata. Seven missing derivatives were subsequently created: Habgood, Pitchford, Spiegel, Fisher, Perriello 1990/1991 and the DCCT documentation. There are now 172 usable indexed derivatives, no remaining pending valid PDF conversion and no unresolved inventory aliases. One historical Mergenthaler-named `.pdf` remains blocked: its bytes are an HTML verification page, not an article PDF. It has been preserved and is not represented as a usable reading copy.

The 174-page DCCT documentation uses native large-document extraction; its scanned article has little usable native text. The scientific claims were verified on original page images, not inferred from conversion success. HTML/XML source copies remain independent accepted reading formats. Archive integrity and extraction are not article-level scientific approval. Details: [archive repair](archive-portability.md).

## Verification

The public-safe build passed: 56 games, 29 report records, 57 reading chapters and 113 search entries. All 60 rendered HTML pages passed structural/internal-link/asset validation; all 56 navigable source pages matched the rendered prose. Canonical physiology sync and its safety regressions, all 29 derived study summaries, interface regressions and git whitespace checks passed. The literature repair suite passed 48 tests earlier in this closeout.

An isolated Edge browser verified desktop search/expansion and compound filters, mobile search/expansion and Escape-menu behaviour without body overflow, and the complete 57-chapter reading edition under print-media emulation. No JavaScript errors were observed. Desktop and mobile screenshots were inspected; an unknown category label for the new support interventions was fixed. Source links use neutral labels because a linked registry or correction is not an alternative full-text article. No new exported PDF was visually audited. Detailed results: [validation record](validation.json). No commit, push, remote publication or private-image edition was requested or performed.

## Remaining priorities

1. **Obtain and appraise pivotal missing reports:** Journey's 2026 outcome paper, Diactive-1's 2025 primary report and 2026 supplement, Diaquarium, Qare & Qure and WeCan full texts. These limit efficacy and endpoint-completeness interpretation.
2. **Finish outcome-specific methodological appraisal:** protocol/amendment histories, allocation and missingness, measurement validity and selective reporting. InsuOnline differences, eddii's allocation/exclusions and Tangbao's scoring/reporting discrepancies are concrete priorities. Source clarification is needed for unresolved Virtual Coach/Fisher arithmetic; AI reconstruction is insufficient.
3. **Reproducible retrieval and independent expert review:** the 15 October bounded search is documented, but the missing historical exports have not been recovered and every earlier database has not been rerun. A methodologist and relevant clinical/education reviewers should review a journal submission.
4. **Complete remaining physiology and access work selectively:** Jones, Banarer and Ostrovski originals, earlier claim-specific wishlist items and the invalid Mergenthaler download. Product installation/playtesting and uniform field-level provenance have not been completed.

## Coverage records

- [Existing 24 reports](existing-study-appraisal.md)
- [Three candidate profiles and their five reports](candidate-appraisal.md)
- [Candidate source-access verification](candidate-source-verification.json)
- [Physiological original-source checks](physiology-closeout.md)
- [Current methods](../../../methods.qmd)
- [Full-text and appraisal wishlist](../../../references/PAYWALLED-WISHLIST.md)
