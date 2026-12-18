# Hypothesis-led editorial review

Date: 3 October 2026. Scope: editorial architecture and chapter-level criticism of the current working tree, not a new systematic search or full primary-source reappraisal.

## Principal conclusion

The knowledge base contains substantial scientific material, but its organising argument is less coherent than its individual appraisals. The most useful revision is to connect the initiating problem, questions, evidence and conclusions, not to increase the number of cautionary sentences or shorten every chapter. Preserve the detailed physiology reference and the factual game catalogue as resources alongside the review's main argument.

The approved initiating quotation has been added to `index.qmd`, with attribution and the date of wording approval. It records one person's experience rather than establishing the inadequacy of all diabetes education. The local public-safe site and reading edition were rebuilt; structural and reading-interface tests passed. No other chapter rewrite was implemented in this review.

## Consultation and actual coverage

The available Antigravity models were verified as `gemini-3.1-pro-high` and `claude-opus-5-5-high`. Both received the same editorial brief and the current academic-review-writing reference, including its adaptations of Dhillon, Webster and Watson, and Denney and Tewksbury. The full writing articles were not sent in these packets. Responses are model critiques, not independent scientific verification.

The corpus contained 56 navigable source files: 26 main/orientation/source documents and 30 physiological reference chapters. The first CLI attempts did not transmit stdin and produced no review; they are excluded. Subsequent file-based attempts produced:

1. Opus: a located coverage table for all 26 main/orientation/source files. Opus then exhausted its individual quota before supplying the first physiology review. The second physiology call was not attempted.
2. Gemini: 16 coverage rows for the 26-file core packet, with acknowledged truncation. Its two physiology responses supplied concrete rows for 17 of 30 physiology chapters despite stronger claims of complete reading. The missing 13 chapters were therefore sent in smaller supplemental packets. Final supplemental coverage is recorded below.
3. The main agent inspected the introduction, discussion, evidence-map and relevant learning, comparison, availability and sustainability passages to adjudicate the principal editorial findings. This was not an independent rereading of every underlying paper.

Catalogue JSON, the 53 expanded product profiles, SVGs and original study evidence were not individually reappraised in these model packets. Existing appraisal records are not upgraded by this review. Raw packets, model output, errors and per-packet file lists are retained privately in `private-literature/editorial-review-2026-10-03/`.

## Findings and editorial decisions

| ID | Location | Finding and proposed action | Decision/status |
|---|---|---|---|
| ER01 | `index.qmd`, From information to experience; Working hypotheses | The proposed benefit concerns guided experimentation, whereas its alternative concerns games generally. Formulate a matched question about the same capability, learners, content and comparison. Keep the broader question of other game purposes separately visible. | Accepted; OPEN |
| ER02 | `index.qmd`, H1; `knowledge/discussion.qmd`, When would the benefit justify the work? | Development burden relative to static materials and delivery cost relative to personal guidance are distinct questions. H1 is not simply wrong: retain both comparisons and distinguish development, recurring maintenance and educator time. | Opus recommendation refined; OPEN |
| ER03 | `knowledge/discussion.qmd`, Conclusions | H1-H4 already receive an assessment. The missing clarity is a similarly explicit answer to the central learning proposition and the resource question. Avoid presenting numbered hypotheses as prospectively tested statistical hypotheses. | Accepted with correction to the claim that hypotheses receive no follow-up; OPEN |
| ER04 | `knowledge/discussion.qmd`, Could other education work just as well? | The learning chapter's randomised-subgroup and credible-comparator results do not inform the discussion sufficiently. Select the most relevant comparisons, including contrary and favourable findings, rather than repeating every study. | Accepted editorially; source recheck required before numerical revision; OPEN |
| ER05 | `knowledge/discussion.qmd`, What must the game represent accurately? | Physiology currently appears mainly as a model-validity requirement. Its delayed and overlapping processes also explain the attribution difficulty motivating the review. Add a short mechanistic bridge, retaining the detailed reference chapters. | Accepted; OPEN |
| ER06 | `knowledge/games/evidence-map.qmd` | Outcome headings are concept-centred, but some subsections still progress one study at a time. Group by the question a comparison can answer, learner role and follow-up. Reuse the study register for a compact comparison; do not create another duplicate game inventory. | Accepted; OPEN |
| ER07 | `knowledge/comparisons/comparative-analysis.qmd`, What participatory research adds; human-factors chapter, Participatory design | Nørlev and MyDiabetic co-design examples are repeated. Human factors can own the detailed co-design analysis; the comparison chapter should retain only the specific contrast relevant to its argument. | Accepted; OPEN |
| ER08 | Evidence map, evaluation, discussion and sustainability | Repeated study summaries create drift in scope: the discussion should preserve Yao's predominantly T2D composition and clarify bant's role as gamified self-management rather than simulation. Use short interpretive references instead of repeating complete appraisals. | Accepted; OPEN |
| ER09 | Physiology orientation/model chapters and regulation | Retrieval stories and revision language, such as “now has one primary home”, distract from scientific explanation. Move process history to records while retaining genuine appraisal limits such as abstract-only support. | Accepted; OPEN |
| ER10 | Learning, comparison, evaluation, human factors, sustainability and discussion | Proposed experiments recur in several locations. Give the research agenda a primary home; retain local explanation of why a test follows from a finding. Do not remove domain-specific reasoning merely to centralise lists. | Accepted in principle; OPEN |
| ER11 | `references/SOURCE-INDEX.md`; wishlist | Opus flags a 2014/2015 Ebrahimpour discrepancy and “appraisal pending” labels beside subsequently appraised sources. Verify publication versions and claim-specific appraisal before correcting; acquiring a PDF does not establish complete appraisal. | Verification candidates, not confirmed errors; OPEN |
| ER12 | Evidence map and discussion, nonpatient learners | Assess education of people without T1D against its actual purpose. A parent providing an outcome rating is not evidence that the parent learned. Distinguish family/peer education from self-management without treating one as intrinsically weaker. | Accepted; OPEN |

## Recommendations not accepted as written

1. Gemini proposes converting the learning-science review into bulleted developer principles. This conflicts with the requested scientific-review format. Preserve synthesis and quantitative context; applications can remain separate.
2. Gemini's physiology conclusion calls games a “superior educational framework”. The consultation established no comparative evidence for that assertion. Reject it.
3. Gemini proposes removing clinical denominators, population distinctions and missing-source qualifications as “defensive emptiness”. Some wording can be improved, but those distinctions prevent material misinterpretations. Relocate reconciliation history; retain consequential uncertainty.
4. Opus describes omitted eddii time-in-range findings as qualifying the absence of a general HbA1c benefit. These are different endpoints. Include a positive finding if relevant to balance, but not as a contradiction of an HbA1c conclusion.
5. Opus recommends removing the taxonomy's Create concept. This is not automatically warranted: the user's question about learners designing their own experiments gives it a legitimate role. Retain it only where it clarifies the difference between applying an existing procedure and designing an investigation.
6. Gemini's proposed alcohol rewrite calls 48 g a “moderate” dose and changes the link between gluconeogenesis and total glucose output. Its nonlinear-insulin rewrite adds an inference about basal-insulin changes. Neither is adopted without original-source verification.
7. A brief navigation page need not become an essay. Opus correctly recognises several routers as adequate; Gemini's recommendation to expand every router would reintroduce redundancy.

## Proposed review architecture

1. **Problem and purpose:** begin with the attributed experience, then define the difficulty to investigate: interpreting delayed, interacting responses and practising decisions. Describe existing structured education fairly; do not claim that leaflets cannot explain interactions or that practice exists only in real life.
2. **Educational question:** for which learner roles and capabilities do game activities add value relative to suitable alternatives? Guided prediction, experimentation and explanation is one specific mechanism, not the definition of all serious games. Retained application, psychosocial learning and support of others require appropriate endpoints.
3. **Resource question:** what happens to development, maintenance, delivery and educator time? Reach alone is not an advantage over digital text. Potential substitution for supervised practice is different from adding a game on top of existing education.
4. **Access and continuity:** retain H1-H4 while distinguishing non-release, non-recommendation, non-use and retirement. Evidence of availability does not explain its causes.
5. **Integrated discussion:** answer the educational and resource questions before assessing access explanations. For each proposition, identify direct evidence, relevant adjacent evidence, contradictory findings and unresolved tests. Do not relabel missing evidence as a negative result.
6. **Conclusion:** answer the questions in the same order. State what is supported, what remains plausible and what is unresolved, without a final promotional promise.

The catalogue and 30 physiology chapters remain independently useful reference resources. The main review should draw on them selectively rather than require every reference paragraph to discuss a game.

## Chapter-level action map: main corpus

These are editorial recommendations, not instructions already implemented. A short router is not deficient merely because it is short.

| Source | Proposed focus |
|---|---|
| `index.qmd` | Place problem, purpose and matched hypotheses together, before navigation; retain the approved personal motivation. |
| `glossary.qmd` | Alphabetise and avoid duplicating the canonical evidence-class definitions. |
| `knowledge/games/index.qmd` | Explain the main design families; any new catalogue counts must be reproducibly derived, not invented. |
| `knowledge/games/evidence-map.qmd` | Compare study contrasts, populations and follow-up; retain decisive numbers in an accessible table. |
| `knowledge/games/availability.qmd` | Keep the access observations here; distinguish a historical mixed-diabetes audit from the current catalogue. |
| `knowledge/comparisons/comparative-analysis.qmd` | Retain action-to-learning contrasts; avoid repeating co-design histories and the evaluation agenda. |
| `knowledge/design/index.qmd` | Retain the concise navigation function. |
| `knowledge/design/learning-science.qmd` | Preserve the strong synthesis; ensure its comparator findings inform the overall conclusion. |
| `knowledge/design/game-mechanisms.qmd` | Keep mechanism-specific interpretation; reduce overlap between application tables. |
| `knowledge/design/evaluation.qmd` | Make this the primary home for evaluation proposals; shorten repeated descriptions of existing trials. |
| `knowledge/human-factors/onboarding-and-accessibility.qmd` | Own the co-design examples; connect safeguards to findings or identify them as proposed design choices. |
| `knowledge/physiology/index.qmd` | Preserve orientation plus the complete reference; do not collapse the reference into the review argument. |
| `knowledge/physiology/glucose-insulin-system.qmd` | Retain mechanisms; relocate retrieval-history notes. |
| `knowledge/physiology/meals-insulin-exercise.qmd` | Retain quantitative context; remove repeated acquisition stories without hiding appraisal limits. |
| `knowledge/physiology/variability-and-safety.qmd` | Check for obsolete revision notes; use the attribution problem to connect with the central review question. |
| `knowledge/physiology/model-families.qmd` | Replace revision-process phrasing with a direct explanation and reference link. |
| `knowledge/regulation/regulatory-boundaries.qmd` | Preserve jurisdiction/function distinctions; separate substantive guidance from update commentary. |
| `knowledge/sustainability/index.qmd` | Retain the distinction between study, product and service. |
| `knowledge/sustainability/why-games-disappear.qmd` | Preserve the four distinct access outcomes; align H1 with both development and delivery comparisons. |
| `knowledge/sustainability/maintenance-patterns.qmd` | Retain the handover example; make AI-assisted maintenance proportionate to its evidence and role. |
| `knowledge/discussion.qmd` | Answer learning, resource and continuity questions in order; avoid repeating full study appraisals. |
| `methods.qmd` | Explain the actual qualitative assessment of the hypotheses; move detailed revision history out. |
| `references/SOURCE-INDEX.md` | Reconcile bibliographic and appraisal-status candidates before changing them. |
| `references/ELIGIBILITY-DECISIONS.md` | Preserve scope distinctions and carry them into narrative uses of the same products. |
| `references/PAYWALLED-WISHLIST.md` | Separate current gaps from resolved acquisition; preserve claim-specific appraisal status. |
| `docs/reviews/2026-09-06_scientific-content-audit/full-text-backlog.md` | Treat as historical audit evidence, not a new scientific chapter. |

## Supplemental physiology coverage and adjudication

Gemini supplied located rows for another 12 chapters in four smaller packets: insulin, aerobic activity, anaerobic activity, exercise-associated inflammation, relaxation/yoga, counterregulatory hormones, dawn phenomenon, Somogyi effect, diurnal sensitivity, glucotoxicity, CGM technology and mathematical modelling. This brings its documented physiology coverage to **29/30**, not 30/30. The final model-comparison packet returned no review because a command permission was unavailable in headless mode. No permission bypass was used. The main agent read that remaining chapter directly.

Thus 55/56 navigable sources received an external model's chapter-specific assessment; the remaining source received a main-agent editorial assessment. This is neither complete dual-model review nor verification of all cited literature. Opus covered the 26 main sources; Gemini covered 16 of those and 29 physiological chapters.

The physiology comments support three selective editorial actions, subject to checking the passages during revision:

1. Split paragraphs when they change from biochemical mechanism to experimental findings or clinical interpretation. Preserve the mechanism and numerical context; paragraph length alone is not evidence of excess detail.
2. Give compared populations and measurement methods clear labels. Do not pool healthy, T1D and animal results into a single numerical conclusion merely to make the prose smoother.
3. Move historical correction language and acquisition notes into appraisal records, retaining limitations that materially constrain the scientific claim.

Several supplemental recommendations were rejected. Physiology reference chapters do not need game-design boxes or repeated answers to the review's uptake hypotheses. The review can draw on these chapters without turning them into developer guidance. Mathematical detail is not removable merely because it requires effort: equations and their assumptions serve the intended modelling readership. Gemini's suggested dawn-phenomenon rewrite would turn a qualified illustration into a more general baseline estimate; it is not adopted. Its glucotoxicity rewrite offers explanations for disappointing clinical trials that require source verification, not stylistic acceptance.

Direct inspection of `knowledge/physiology/reference/29-model-comparison.qmd` found a useful comparative table and consistent purpose/evidence/access profiles. The principal editorial issue is correction-history wording: for example, “not the previously described 20% circadian sensitivity oscillation” presupposes an earlier error the reader need not know. State the actual parameterisation and retain its citation. Similarly, distinguish necessary scientific contrasts from repeated rebuttals of obsolete claims. Keep protocol-specific validation limits, equations and quantitative examples. Scientific revisions must be made in canonical `BG-SCIENCE.md` and synchronised, not edited into the generated chapter.

## Outstanding implementation

The broad editorial rewrite, record reconciliation, fresh source checks and catalogue-profile assessment remain open. Opus physiology criticism cannot be claimed until quota is available and that work is actually performed. No commit, push or publication was performed.
