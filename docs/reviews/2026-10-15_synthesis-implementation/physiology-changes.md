# Physiology corrections: claim and change ledger

15 October 2026. Authorised implementation of plan A03–A08 and physiological A15, with the two read-only physiology audits. Scope: canonical `docs/BG-SCIENCE.md` in the sibling Diabetes Simulator project; this ledger. No simulator code, importer, generated knowledge-base chapters, archive metadata, commit or publication changed by this subtask. Parent owns import, build and final Argon/Opus review.

## Review packet: implemented results and evidence limits

- **A03 fixed:** the exercise chapter now describes stimulus-specific glucagon responses and variable loss during months to years, consistent with the counterregulation chapter. No universal five-year cutoff. Bengtsen's original sections 3 and 7 distinguish hypoglycaemia from exercise; the review does not establish a fixed onset or the same response amplitude for every stimulus.
- **A04 fixed:** a greater insulin requirement per carbohydrate gram means lower ICR in g/U, higher U/g. Removed the deterministic breakfast-dose instruction; distinguished fasting dawn physiology from post-meal outcomes and T2D meal evidence.
- **A05 fixed identities:** Bengtsen2021 is e15009/PMC8371343, not e14969/PMC8421678. PMID31667789 is Haahr & Heise, *Clin Pharmacokinet*2020;59:155–172 (online2019), not the merged Heise pooled-study/Drugs reference. The linked Heise2017 trial had46 participants, not the pooled218 claim; its own abstract supports the stated early-exposure effects. PMID2406181 is Perriello1990, not Møller1990. PMID9415946 is Leproult1997 on sleep loss, not the stated Pruessner awakening paper; removed that mismatched citation and unsupported awakening percentages.
- **A06 fixed by bounded synthesis:** removed the uncited stress–CGM coefficient, behavioural dominance and missed-bolus ranking, deterministic chronic-stress insulin drift, seasonal activity dominance and inferred temperature causation. A conditional association after adjustment is not a causal mediation estimate. Weather/HbA1c correlations and age-group differences do not partition mechanisms.
- **A06 additional verified corrections:** Wiesli2005 had two separate groups of20, not one20-person crossover across fasting/fed states; removed unsupported30% AUC claim. Riazi2004 preserves same-/next-day heterogeneity. Sommerfield2004 is T2D. Uchendu2017 combines T1D/T2D and reports no significant long-term glycaemic effect. Fisher2016 used28-item T1-DDS in224 adults:42.1% elevated distress;20% crossed its threshold over9months. The latter was misreported as high-distress prevalence on DDS-17.
- **A07 narrowed, not a complete new clinical review:** removed fixed illness multipliers/recovery weeks, unsupported child/adult flux ranking and ketone-threshold validation language. Removed unsourced overnight TIR/alarm/fear ranges and the unmatched So-ngern270kcal claim. Reutrakul2016 now supplies its actual population, measurement and uncertainty: OSA estimate51.9%(95%CI31.2–72.6), four studies/n186; no population-wide or causal inference.
- **A07 DCCT/EDIC corrected:** replaced bundled per-HbA1c percentages,9% breakpoint,17-year common effect and inferred molecular dominance with identified1993 randomised trial contrasts and the2000 four-year follow-up. HbA1c separation narrowed, not disappeared. DCCT trial effects are original-abstract supported; EDIC relevant original Methods/Results/Discussion inspected. Added Brasacchio2009 endothelial-cell context and full reference; cell-culture persistence is not a demonstrated clinical mediator.
- **A08 fixed:** repeated-cycle observations are not cross-sectional surveys. Tatulashvili overall P=.02 differs from late/early contrast P<.001. Levy's stable findings and Monroy's mixed endpoints are preserved; nonsignificance is not equivalence or proof of algorithm compensation. Removed population-wide phase and dosing conclusions, unsupported day-to-day comparison and pregnancy dose trajectory.
- **Additional earlier-audit repairs:** removed unverified fructose partition, antibody prevalence, muscle-flow table numbers and beta-cell-loss percentage. Corrected Liljeberg/Frost citation use to the interventions actually studied; Frost's psyllium finding was null. Narrowed a claimed absence of microbiome evidence to the scope appraised. Added the older antibody experiment without treating it as modern-product prevalence.
- **A15 fixed:** Somogyi is labelled a hypothesis; DKA diagnosis proportions, recurrent episodes, person-time and case fatality are distinct. Removed undated universal DKA rates and mortality plateau. Corrected exercise chapter8 links, removed the obsolete arithmetic rebuttal, and replaced model/injection correction-history narration with substantive scope boundaries. Archived access-history details are retained below.

**Status interpretation:** errors and overclaims above are corrected. Missing evidence is resolved editorially by removal/narrowing, not by pretending the underlying scientific question is answered. This pass is not a fresh verification of every unchanged number or citation in the 29-section reference. Broad clinical recommendations and current device performance remain outside its scope.

## Provenance and preservation

- Canonical path: `D:/Dropbox/Kristian/Diabetes/Diabetes Simulator - Virtuel udforskning af din virkelighed/docs/BG-SCIENCE.md`.
- Before: version2026-10-04-v1; SHA256 `DCE6D03D5C7F9F48FC42E9412ADB86D72D72DBC7806F9FBDBD4929779F1BFD27`;551796bytes.
- After: version2026-10-15-v1; SHA256 `E0636FF1BECBB997D719F2B0BE56013DB0FC10B4C460D91D3D4F72C1A0BD0171`; 544565 bytes.
- Backup: `C:/Users/krist/Documents/Codex/2026-10-15/k/work/implementation-20261015/BG-SCIENCE.before-physiology.md`.
- 99 original-line replacement/insertion records, including bibliographies; original anchors and every implementation footer preserved. Detailed mechanisms, existing model equations and the strong model-comparison synthesis retained.
- Exact before/after text and original line numbers: `C:/Users/krist/Documents/Codex/2026-10-15/k/work/implementation-20261015/physiology-exact-changes.json`.

## Original-source checks and access

Relevant original full-text sections inspected; not a claim that every article was read cover to cover:

| Source | Original locator and inspected evidence | Limit |
|---|---|---|
| Bisgaard Bengtsen & Møller2021 | PMC8371343 XML; sections3,6,7, conclusion; bibliographic record PMID34405569 | Review-level synthesis; underlying human trials not all reappraised |
| Mianowska2011 | PMC3052478 XML; Results, Discussion, figure captions | Retrospective weather/HbA1c analysis, no mediator identification |
| Reutrakul2016 | PMC9554893 XML; Results on sleep and OSA, Discussion/limitations | Mostly observational primary studies; contemporary alarms/AID not established |
| Reutrakul & Van Cauter2014 | Existing archived original PDF, printed p161 | Mechanistic review; heterogeneous protocols, substantial T2D/healthy evidence |
| DCCT/EDIC2000 | PMC2630213 original HTML; relevant Methods, Results and Discussion | Four-year endpoints and residual HbA1c separation; not a17-year common effect |
| Brasacchio2009 | PMC2671038 XML; Methods, Results, Figures1–2 captions | Bovine/human endothelial cells,30mmol/L exposure16h and six-day follow-up; not clinical T1D mediation |

Indexed original abstracts or identity records retrieved locally through EuropePMC, with PMID matched to title/authors/DOI:34405569,31667789,2406181,21188352,27692274,16043731,15536020,35869507,39898554,35099294,8942413,12571662,9415946,8366922,36093857,27472405,27878566,10666428,15451897,6337896,27118163,26748793,24628249. Numerical replacements based only on abstracts are labelled in the canonical text; identity-only records do not establish detailed claims.

The two newly introduced URLs were fetched locally with HTTP200 and matching original titles/content:

- [DCCT/EDIC2000 original full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC2630213/).
- [Brasacchio2009 original XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2671038/fullTextXML).

Scratch evidence is under `work/implementation-20261015/physiology-sources`; new-URL results are in `physiology-new-url-validation.json`. No new original was installed into the shared private archive by this subtask.

Outstanding access/source limitations:

- Phelan2022 official PDF returned403; bibliographic identity PMID36093857 was verified, but the guideline was not newly appraised in full. No new dosing schedule or threshold claim was introduced. Existing previously qualified guideline content remains.
- Levy2022 and Fisher2016 XML returned500; Levy PMC HTML was a browser challenge, not verified full text. Tatulashvili, Monroy, Wiesli, Riazi, Frost, Liljeberg, Heise2017, Bolli1983, Uchendu and DCCT1993 detailed full-text appraisal remains pending for the bounded claims used here.
- A NCBI PDF collection retrieved while seeking DCCT1993 had174pages; the requested article was not independently located and read there. It was not counted as successful full-text verification.
- Archive `-Check` reported the literature runtime missing. No archive refresh, conversion or workaround was run. Parent records broader archive status and any authorised future intake.
- Removed source-section28/29 access notes recorded22September2026 browser challenges for PubMed/PMC/AAU, a Yale certificate failure and a Hovorka publisher challenge; those were historical access observations, not evidence that sources are currently unavailable. Existing Hovorka original-appraisal status was preserved without claiming a new reappraisal.

## Validation and remaining work

Source hash checked before both writes; backup hash independently matched. All30 distinct explicit chapter-link targets resolve to preserved anchors. Every implementation footer is byte-for-text unchanged. Targeted invalid identities and phrases were absent after correction; version occurs once. Two new URLs were validated by content identity, not status alone. No build/sync was run by this subtask.

Unresolved source requests remain **open** rather than implied complete: primary full texts listed above, a directly applicable quantitative fructose/antibody/muscle-perfusion source if those estimates are later reintroduced, contemporary device-specific sleep/alarm evidence, a defined stress–CGM causal analysis, and endpoint-specific longer-term DCCT/EDIC reports. Current narrowed prose does not depend on the removed values. Parent must import the final hash, run its semantic/build checks, and reconcile Argon/Opus findings before declaring the combined work complete.


## Opus follow-up adjudication

The six actionable findings were checked against the actual canonical context and available original sources. Seventeen passages were amended; these are the exact final passages in `work/implementation-20261015/physiology-opus-exact-changes.json`. This is a targeted correction pass, not a new appraisal of every unchanged claim.

1. **Accepted — dawn mechanism and age/duration.** Removed the residual mechanistically decisive/non-redundant cortisol–GH statement, fixed GH peak/lag values and the intracellular-mechanism inference. Perriello 1990 supports a GH perturbation effect under its protocol; it does not estimate cortisol's independent contribution. Perriello 1991 associates magnitude with diabetes duration (r = −0.72), not chronological age. Edge 1990 supports a distinct adolescent GH finding. The original indexed abstracts were inspected; these studies' full texts remain open.
2. **Accepted — dawn identity, IQR and endpoint.** PMID 31630987 is Ostrovski et al., 2020 (online 2019), DOI 10.1016/j.jcjd.2019.08.003, not Carlson. Its 17/33 (52%) describes cases; the 58.1% (IQR 28.8–110.6%) and 65.5% (IQR 45.6–87.4%) describe increases in insulin requirement among cases in separate samples. The definition is a rise above 20% for at least 90 minutes. Perriello 1991 used intravenous insulin via a Harvard pump, not a Biostator; its peak/nadir requirements and average-window magnitude are different contrasts. These protocol-specific frequencies are not one CGM-defined population prevalence. Values and designs are labelled as original-abstract supported.
3. **Accepted — extended dawn.** Removed the unverified synonym and causal GH/hepatic-clearance account. Porcellati 2013's relevant original full-text discussion distinguishes T1D from the T2D post-breakfast CGM findings; the text now preserves that scope. The underlying Monnier study was not independently reappraised, and no new T1D effect size is inferred.
4. **Qualified acceptance — sleep summary.** The reviewer packet omitted an unchanged Buxton paragraph, so the assertion that only the Spiegel experiment preceded the summary was not a complete account of the canonical text. Nevertheless, the general summary was ambiguous and is deleted. Buxton 2010's original Results/Discussion show increased cortisol and no significant correlation between hormone changes and insulin-sensitivity changes. The paragraph now says so, records modafinil/placebo exposure and does not infer absence of hormonal mediation from a null correlation. The stray T1D spacing error is fixed.
5. **Accepted — stress design.** Gonder-Frederick 1990 used standardised laboratory stressors; Riazi 2004 was ambulatory. The sentence separates their designs and no longer claims a positive-responder majority across both. Original indexed abstracts support the correction.
6. **Accepted — AGE mechanism and persistence.** Deleted the unverified triosephosphate-oxidation/within-minutes methylglyoxal step instead of substituting a new unverified biochemical explanation. Goldin 2006's indexed original review abstract supports matrix crosslinks, RAGE/NF-κB signalling, permeability and reactive oxygen species. The text distinguishes crosslink-forming AGEs, narrows matrix injury to a contributing mechanism and removes the self-sustaining feedback assertion after glycaemia normalises. This abstract does not establish the clinical mediator of metabolic memory; original full-text mechanism appraisal remains open.

**Additional checks inside the reviewed passages.** Removed the uncited Diamond/BioCycle sample/percentage claims, the Schmidt nocturnal glucose cutoff, fixed GH peak/lag values and the unverified fed/fasting/DKA β-hydroxybutyrate ranges. Yki-Järvinen 1984's seven-person clamp and null phase contrast replace the unsupported general menstrual-mechanism account; nonsignificance is not equivalence. Jones 1998 and Banarer 2003 now have their actual adolescent/adult populations, group sizes and distinct sleep responses, without a general home-awakening probability or universal 24–48-hour impairment. Ludvik 1997 distinguishes total splanchnic uptake (37.8%) from first-pass uptake (26.5%) in six controls; neither is a measured hepatic-versus-intestinal partition or universal T1D fraction. Original abstracts support those bounded statements; full-text appraisal remains pending.

**Not confirmed as an error — Fisher denominator.** The original abstract reports N = 224, 42.1% elevated distress and 20% crossing the threshold over nine months, but does not expose every analytic denominator. Its percentage need not be an integer count divided by the full enrolled N. The source-reported percentage is retained without inventing an event count or denominator. The detailed analytic denominator remains open until original full text is appraised.

Thirteen additional original indexed records were matched and their relevant abstracts inspected: PMIDs 31630987, 2055337, 6751733, 6389230, 6376531, 9614256, 12716752, 9410915, 3891471, 2226381, 16894049, 20585000 and 2096008. Perriello 1990 (2406181) and Fisher 2016 (27118163) were rechecked. Abstract access is explicitly distinguished from full-text access.

Two additional original full texts used, ready for the parent's specific archive intake:

- Buxton et al. 2010, *Sleep Restriction for 1 Week Reduces Insulin Sensitivity in Healthy Men*, DOI 10.2337/db09-0699, PMC2927933. [Original XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2927933/fullTextXML); local `physiology-sources/Buxton2010.xml`; SHA256 `8D0AD6687EFDDF69FD570677A3FFBC2CD4232780D28238879B2F2298FFD43159`. Read boundary: hormone-assay Methods, relevant Results/Figure 3 and correlation analysis, relevant Discussion; not a claim of complete cover-to-cover appraisal.
- Porcellati et al. 2013, *Thirty Years of Research on the Dawn Phenomenon: Lessons to Optimize Blood Glucose Control in Diabetes*, DOI 10.2337/dc13-2088, PMC3836156. [Original XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3836156/fullTextXML); local `physiology-sources/Porcellati2013.xml`; SHA256 `5B909826B462FFA8B22FDFC1345885A2FF6FC324957DD2F9BA8DCD8E35F2E95A`. Read boundary: relevant T1D/T2D dawn and post-breakfast observational discussion; underlying cited studies not all independently reappraised.

Pre-Opus canonical SHA256: `46D0C42CA06383D1D407AF287AEFF31A87170194A387348125AE4D11EBB26739`. Backup: `work/implementation-20261015/BG-SCIENCE.before-opus-followup.md`. Canonical SHA256 at the first Opus follow-up: `0A8E6BF74C748A62D8E7094B7DDB6ADA93C9F096B51FF34AA08AD084C39AABEE`; version 2026-10-15-v1; 544635 bytes. All explicit anchors, chapter-link targets and implementation footers remain preserved; no new canonical external URL was introduced in this follow-up. Parent owns re-import, build and the focused reviewer follow-up.


## Final bounded checks after Opus follow-up

Opus confirmed all six initial findings resolved. Three final checks and one optional wording cleanup were completed; this was not a new broad audit.

- **AGE list corrected:** MG-H1 was removed from the Schiff-base/Amadori example list. No replacement biochemical formation claim was introduced.
- **Jones 1998 retained:** the original indexed abstract (PMID 9614256), Results, explicitly reports “no one was awakened during the hypoglycemic phase.” This supports the bounded experimental statement; the text continues to reject a general probability of failed awakening at home. The original full text remains unappraised.
- **Spiegel 1999 corrected using the actual original measurement:** Methods, printed p1437, describes the Pearson autocorrelation coefficient between successive RR intervals, computed over five-minute periods. Results, pp1437–1438, report a higher value during restriction than recovery (P < 0.02). The paper says this index correlates with LF/HF; it does not say LF/HF itself was the reported measurement. The reviewer's proposed LF/HF replacement was therefore not adopted. Canonical wording now names the autocorrelation coefficient and calls it an indirect autonomic proxy, consistent with the later HRV caveat.
- **Fisher already explicit:** the current distress paragraph states that these figures were checked against the indexed original abstract and that full-text appraisal remains pending. No additional change was necessary; the analytic-denominator limitation remains open.
- **Optional cleanup applied:** removed the redundant refutation of β-cell compensation/hepatic clearance from the Yki-Järvinen paragraph, retaining the actual null finding and its limits.

New original reading copy for specific parent intake: `work/implementation-20261015/physiology-sources/Spiegel1999.pdf`, 77965 bytes; title *Impact of sleep debt on metabolic and endocrine function*, Spiegel, Leproult and Van Cauter, *Lancet* 1999;354:1435–1439; DOI `10.1016/S0140-6736(99)01376-8`; [original-article PDF mirror](https://www.jvsmedicscorner.com/Physiology_files/Impact%20of%20sleep%20debt%20on%20metabolic%20and%20endocrine%20function.pdf); SHA256 `B4CBB507840D4424D762D43FD89B37F37A4DEFAD2CE2E6AAF6E14026DE9F0BBD`. Read boundary: title/bibliographic identity and relevant RR-measurement Methods and Results on pp1437–1438. This is the original five-page article, not a secondary summary; no claim of full cover-to-cover reappraisal is made.

Final canonical SHA256: `E0636FF1BECBB997D719F2B0BE56013DB0FC10B4C460D91D3D4F72C1A0BD0171`; version 2026-10-15-v1; 544565 bytes. Pre-closeout backup: `work/implementation-20261015/BG-SCIENCE.before-final-closeout.md`. Three precise final passage changes are recorded in `physiology-final-closeout-changes.json`; the cumulative file remains at 99 original-line records. All 31 anchors, 30 internal targets and 24 implementation footers are preserved. No new canonical external URL. Parent owns final import and build.
