# Comparison coding manual — 15 October 2026

Version 1.0. This is an operational desk-research codebook, not a validated instrument or an independently double-coded systematic review. The question is: what can a learner do, for which purpose and role, and what would demonstrate the intended result?

## Records and provenance

One comparison row joins one `game_id` to `data/games.json`. It stores only reviewer-assigned `intended_use_stratum`, `primary_family`, `assessment_proposal`, `note` and `provenance`. It does not duplicate factual audience, objectives, gameplay or outcomes. The renderer obtains those from `target_population`, `learning_objectives`, `core_gameplay_loop`, mechanism fields and linked `evidence.study_ids`. Report identifiers resolve to `data/studies.json`.

Provenance identifies `classification: reviewer_inferred`, source path, source fields, coding date and `playtest_status: not_playtested`. This identifies the basis of the grouping; it does not turn developer descriptions into measured evidence. Preserve original-study, developer and reviewer distinctions in the joined records. A listed objective is not necessarily a tested outcome.

## Coding procedure

1. Confirm product ID and distinguish the described version from evaluated versions. Read audience, objectives, gameplay, mechanisms, evidence limitations and links together.
2. Assign intended use before activity family. If only requirements/design work exists, use `Design requirements`; if purpose or identity remains unresolved, use `Unresolved concept`.
3. Assign family from the dominant learning or support activity. Interface genre alone is insufficient: cosmetic medical devices in a life-simulation game do not establish physiological learning. Secondary mechanisms stay in canonical fields and notes.
4. Prefer the most specific supported family: food classification is `Food learning`; injection sequence is `Procedural preparation`; learning through choices and simulated consequences is `Causal system`. `Supported learning` identifies a facilitated programme where support is central and no more specific dominant activity is documented.
5. Distinguish fictional character care from rewards tied to a person's real monitoring or care routine. A character alone does not settle this distinction.
6. Write a purpose-matched assessment proposal and limitation, explicitly as recommendations. Use `Insufficiently characterised` where evidence cannot support a primary activity family.
7. Check report links, actual populations, exposure, outcomes and reading depth. Do not assign effect categories from the family or objective. Record later disagreements and changes with their reasons and dates.

Unknown is legitimate. Empty fields are incomplete extraction, not zero participants, no adverse events, no objective or a null effect. An unavailable download or ended trial alone does not establish product retirement.

## Intended-use strata

| Value | Rule and boundary |
|---|---|
| Education | Explicit learning, competence, coping or communication purpose, including fictional practice |
| Continuing support | Main loop supports recurring real-life management, logging, reflection or adherence; learning may be secondary |
| Mixed education/support | Instruction and ongoing support are both substantive parts of the recorded intervention |
| Experience/awareness | Representation, lived experience, awareness or community; no instructional or clinical effect implied |
| Physical activity/support | Physical activity is the principal intervention, mediated by a game or gamified support |
| Professional training | The intended learner practises professional decisions |
| Design requirements | Requirements or design work are documented without a sufficiently characterised playable intervention |
| Unresolved concept | Identity or purpose remains too incomplete for assignment |

These strata aid navigation, not causal attribution. Notes preserve overlaps. Adjacent strata must not silently enter a denominator described as T1D patient education.

## Primary activity families

| Value | Dominant activity |
|---|---|
| Causal system | Make choices and inspect consequences in a fictional system; physiological validation is not implied |
| Character care | Care for a fictional character through diabetes-related activities |
| Knowledge practice | Recall or apply diabetes information through tasks/contextual decisions without a sufficiently documented causal-system loop |
| Food learning | Identify, classify, count or reason about foods and carbohydrates |
| Procedural preparation | Rehearse the sequence of a practical procedure |
| Emotion/communication | Practise emotional awareness, coping, communication or interpersonal situations |
| Supported learning | Learn within a facilitated programme, social environment or educator-supported sequence |
| Real-data/routine support | Use real health information or care routines with rewards, reflection or game features |
| Experience/representation | Encounter a represented experience, narrative, community or identity feature |
| Physical activity | Perform activity mediated by a game or gamified programme |
| Clinical cases | Make professional decisions in simulated cases and receive feedback |
| Insufficiently characterised | Available records do not establish a more specific principal activity |

## Ten-record source-field pilot actually performed

On 15 October 2026 the methods reviewer compared the proposed map with current canonical genre, objectives, roles and gameplay fields for ten deliberately varied records. This was one AI-assisted reviewer's consistency pilot, not independent recoding, a reliability study or a new product/source verification. The assignments were compatible with those fields; limitations remain in canonical records.

| ID | Stratum / family | Basis and boundary |
|---|---|---|
| `glik` | Education / Causal system | Food and insulin change represented glucose and movement; not a validated prediction model |
| `heroic-diabetes` | Education / Supported learning | Missions alongside educator and family contact; a bundled intervention |
| `eddii` | Continuing support / Real-data/routine support | Real CGM/logging with rewards; clinical evidence does not establish educational transfer |
| `sims4-medical-wearables` | Experience/awareness / Experience/representation | Cosmetic representation without diabetes-management mechanics |
| `packy-and-marlon` | Education / Knowledge practice | Contextual diabetes decisions in an adventure; no physiological validation implied |
| `food-quiz` | Education / Food learning | Food classification and correctness feedback |
| `koodak-e-tavana` | Education / Procedural preparation | Injection sequence and coping; practical competence needs separate assessment |
| `emoticare` | Education / Emotion/communication | Emotion-focused tasks and reflection; psychosocial and clinical outcomes separated |
| `exert1d` | Physical activity/support / Physical activity | Game-mediated activity with T1D support |
| `insuonline` | Professional training / Clinical cases | Clinician decisions, not patient self-management evidence |

This pilot does not certify remaining rows. Later source checks may change assignments; retain dates and reasons. No independent human double coding was conducted.

## Outcome and assessment rules

An outcome record should identify report, underlying sample/trial linkage where established, tested version, learner role, construct, instrument, comparator, time point, denominator, estimate/uncertainty, missingness and source locator. The existing study register remains authoritative. `assessment_proposal` is a recommendation, never observed results.

* `not_tested`: an inspected original establishes that the construct was not assessed; not a negative result.
* `null`: the specified checked contrast did not demonstrate a difference; retain estimate/interval where available. Nonsignificance is not equivalence.
* `positive`: the checked result favours the intended outcome. Retain whether controlled, uncontrolled or observational; the label confers no causal upgrade.
* `mixed`: checked components or time points in a defined domain differ and are explicitly listed; not a vague product-level score.
* `unknown` or unassigned: original result not inspected, reporting unclear or extraction incomplete. Harmful findings require explicit description rather than a favourable label.

Do not fill every comparison cell with one of these labels. This revision does not formally recode all outcomes. Positive knowledge cannot fill an unmeasured transfer or HbA1c cell. An exploratory high-use subgroup cannot replace the randomised contrast. Protocol endpoints are planned; registry results are a separate source type; several reports of one trial must not multiply its sample.

## Acceptance checks

Each comparison ID resolves to one game; linked report IDs resolve to the study register. Groupings retain inference provenance and no implied playtest. Audience/objectives displayed in the comparison come from canonical fields. Unknown and proposed assessments stay distinct from observed evidence. Counts specify unit/date; historical snapshots remain historical. A formal review still needs a defined protocol, broader reproducible retrieval and appropriately independent screening/appraisal; this manual alone does not supply them.
