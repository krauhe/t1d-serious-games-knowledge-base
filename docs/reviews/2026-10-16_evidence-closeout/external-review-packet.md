# Proposed external scientific review packet — 16 October 2026

This packet contains editorial study appraisals, bibliographic metadata and proposed/current knowledge-base prose. It contains no source PDFs, complete article texts, credentials, personal health records, or local file paths. The requested destinations are Gemini 4 Argon through Google Cloud and Claude Opus 5.5 through Antigravity. Source checks stated here are editorial checks, not source verification by the external reviewer.

## Candidate study records

### diabetes-journey-design-2022

```json
{
  "id": "diabetes-journey-design-2022",
  "game_id": "diabetes-journey",
  "report_citation": "Schmidt et al. (2022), Learning experience design of an mHealth self-management intervention for adolescents with type 1 diabetes",
  "report_urls": [
    "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9580427/fullTextXML"
  ],
  "intervention_version": "Development version tested April–June 2020; seven modules examined across six sessions, not six complete programme courses.",
  "purpose": "Programme development, usability and learner experience",
  "design": "Iterative design with six remote, facilitated think-aloud usability sessions; no efficacy comparator.",
  "population": "Six English-speaking adolescents aged 13–17 with T1D for more than one year; all reported technology/online-learning experience.",
  "sample": {
    "reported": 6,
    "randomised": null,
    "analysed": 6
  },
  "outcomes": [
    {
      "construct": "Perceived usability",
      "instrument": "System Usability Scale (SUS), adapted to the reviewed module",
      "follow_up": "Immediately after each facilitated session",
      "denominator": 6,
      "reported_result": "Mean SUS 86.25/100 (SD 9.19; range 77.5–100), Table 5. This is perceived module usability, not a learning gain or diabetes outcome."
    },
    {
      "construct": "Learner experience",
      "instrument": "Think-aloud, observation and retrospective interview",
      "follow_up": "During/after module review",
      "denominator": 6,
      "reported_result": "Participants described useful interactive content and consistent design; navigation labels, unclear instructions and interactive-task defects prompted revisions. No independent learning or clinical effect was tested."
    }
  ],
  "appraisal": {
    "allocation": "No randomisation or comparator in this design study.",
    "measurement": "Facilitated self-report/observation; five laptop users and one smartphone user.",
    "missing_data": "All six supplied SUS; modules and design iterations varied.",
    "selective_reporting": "Formative evaluation, not a registered efficacy endpoint analysis.",
    "conflicts": "Developer/research-team evaluation; publicly funded programme.",
    "limitations": "Small technologically experienced sample, predominantly White; each session covered selected modules. No daily-life transfer or treatment effect inferred."
  },
  "extraction_status": "Targeted full-text programme, usability methods/results and limitations appraisal.",
  "support_depth": "Original XML Program description; Usability testing procedures/participants; Tables 3 and 5–7. Retained PDF Table 5, printed p. 2194/PDF p. 24, visually checked.",
  "appraised_on": "2026-10-16"
}
```

### diabetes-journey-trial-2025-registry

```json
{
  "id": "diabetes-journey-trial-2025-registry",
  "game_id": "diabetes-journey",
  "report_citation": "Driscoll et al. (2025), Intervention to reduce barriers to type 1 diabetes self-management: Diabetes Journey study design and participant characteristics, with affiliation corrigendum; NCT04404556 sponsor-posted results (15 July 2025). Modi et al. (2026) results report linked but not full-text appraised.",
  "report_urls": [
    "https://pmc.ncbi.nlm.nih.gov/articles/PMC11994281/",
    "https://pmc.ncbi.nlm.nih.gov/articles/PMC12042737/",
    "https://clinicaltrials.gov/api/v2/studies/NCT04404556",
    "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:42176729&format=json"
  ],
  "intervention_version": "Therapist-supported web programme delivered in the 2020–2024 trial; session assignment tailored to measured adherence barriers.",
  "purpose": "Feasibility, acceptability and reduction of self-management barriers",
  "design": "Randomised parallel trial against enhanced standard of care (T1D Toolkit plus educator contact). The allocation scheme and eligibility were amended during COVID-19. Outcome extraction here is descriptive sponsor-posted registry data, not the inaccessible 2026 journal analyses.",
  "population": "Adolescents aged 12–17 (lower limit initially 13), T1D for more than one year, English-speaking and elevated Stress/Burnout and/or Time Pressure/Planning barrier scores.",
  "sample": {
    "reported": "195 consented; registry flow reports 13 screen failures and 20 prerandomisation withdrawals",
    "randomised": 162,
    "analysed": "Outcome-specific; 126 barrier, 112 HbA1c and 115 quality-of-life observations at 6-month follow-up in registry"
  },
  "outcomes": [
    {
      "construct": "Barriers to Diabetes Adherence Questionnaire-Youth Report Stress/Burnout Subscale",
      "instrument": "Stress and Burnout Scale - assesses frustration and feeling burned out by diabetes and its management. Score range from 1-5, with higher scores representing greater barriers.",
      "follow_up": "6-month follow-up",
      "denominator": "Diabetes Journey 72; enhanced standard of care 54",
      "reported_result": "Posted registry means (SD): Diabetes Journey 2.36 (0.90), enhanced standard of care 2.31 (1.05). No adjusted between-group contrast, confidence interval or test is posted; these descriptive values do not establish superiority, equivalence or a null treatment effect."
    },
    {
      "construct": "Barriers to Diabetes Adherence Questionnaire - Youth Report Time Pressure/Planning Subscale",
      "instrument": "Time Pressure and Planning Subscale - assesses the time and energy it takes to plan for diabetes self-management, including carrying supplies and making management decisions. Score range from 1-5, with higher scores representing greater barriers.",
      "follow_up": "6-month follow-up",
      "denominator": "Diabetes Journey 72; enhanced standard of care 54",
      "reported_result": "Posted registry means (SD): Diabetes Journey 1.92 (0.58), enhanced standard of care 2.03 (0.89). No adjusted between-group contrast, confidence interval or test is posted; these descriptive values do not establish superiority, equivalence or a null treatment effect."
    },
    {
      "construct": "Hemoglobin A1C",
      "instrument": "A blood test that measures the average blood sugar levels over the past two to three months.",
      "follow_up": "6-month follow-up",
      "denominator": "Diabetes Journey 63; enhanced standard of care 49",
      "reported_result": "Posted registry means (SD): Diabetes Journey 8.06 (1.72), enhanced standard of care 7.98 (1.67). No adjusted between-group contrast, confidence interval or test is posted; these descriptive values do not establish superiority, equivalence or a null treatment effect."
    },
    {
      "construct": "Type 1 Diabetes and Life -Youth Report",
      "instrument": "Total Quality of Life Scores range from 0-100, with higher scores indicating better quality of life",
      "follow_up": "6-month follow-up",
      "denominator": "Diabetes Journey 65; enhanced standard of care 50",
      "reported_result": "Posted registry means (SD): Diabetes Journey 65.84 (14.71), enhanced standard of care 65.82 (18.32). No adjusted between-group contrast, confidence interval or test is posted; these descriptive values do not establish superiority, equivalence or a null treatment effect."
    },
    {
      "construct": "Diabetes-management behaviour / CGM outcomes",
      "instrument": "Planned time in range, glucose checks, carbohydrate entries and insulin boluses",
      "follow_up": "6-month follow-up",
      "denominator": "Not posted",
      "reported_result": "Registry marks these four outcomes NOT_POSTED. Journal-result extraction remains unresolved; no result category assigned."
    },
    {
      "construct": "Adverse-event reporting",
      "instrument": "Sponsor-reported, non-systematic adverse-event collection",
      "follow_up": "Approximately 9 months",
      "denominator": "97 Diabetes Journey; 65 comparator",
      "reported_result": "Registry reports no deaths; 0/97 versus 1/65 with a serious adverse event and 50/97 versus 39/65 with other reported events. These categories include psychological, medical and other events; neither causation nor comparative safety follows from these counts."
    }
  ],
  "appraisal": {
    "allocation": "Initial 2:1 allocation changed to 1:1 in August 2022; stratification also changed. Control included relevant education and human contact.",
    "measurement": "Patient-reported barrier and quality-of-life outcomes; HbA1c from clinical data. Registry tables contain descriptive means, not the journal model estimates.",
    "missing_data": "Registry flow: 97/65 started; 80/61 completed intervention. Outcome denominators vary; optional later follow-up and protocol changes require the 2026 analysis for interpretation.",
    "selective_reporting": "No registry results posted for four planned behaviour/CGM endpoints. The 2026 publication is bibliographically linked, but its full text returned publisher access blocks.",
    "conflicts": "Programme developers conduct the research; NIH funding recorded.",
    "limitations": "Do not pool the baseline paper, correction, registry and result paper as independent trials. Baseline abstract says 163 randomised while Methods and registry flow say 162; correction changes affiliations only. No adjusted efficacy conclusion extracted."
  },
  "extraction_status": "Baseline methods and original correction inspected; original registry results extracted; 2026 journal full text unresolved.",
  "support_depth": "Driscoll retained PDF pp. 4–7; registry participantFlowModule and outcomeMeasuresModule, group IDs OG000=Journey/OG001=control; correction complete body paragraph. Registry 162 is used with source attribution, not silently substituted into the inconsistent abstract.",
  "appraised_on": "2026-10-16",
  "related_reports": [
    {
      "relationship": "Results paper for NCT04404556; metadata only, no numerical outcome extraction from abstract",
      "url": "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:42176729&format=json"
    }
  ]
}
```

### diactive-1-usability-2025

```json
{
  "id": "diactive-1-usability-2025",
  "game_id": "diactive-1",
  "report_citation": "Hormazábal-Aguayo et al. (2025), Evaluating the usability of Diactive-1: mHealth for personalized exercise and education in children and adolescents with type 1 diabetes",
  "report_urls": [
    "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12004306/fullTextXML"
  ],
  "intervention_version": "Research Diactive-1 app used during 24-week resistance-training intervention; no public build identifier established.",
  "purpose": "User-rated app quality and perceived impact",
  "design": "Uncontrolled user-quality assessment within the intervention arm of NCT06048757; not an independent randomised usability comparison.",
  "population": "Spanish-speaking youth aged 8–18 with T1D, recruited in Navarra, with access to a compatible smartphone/tablet and internet.",
  "sample": {
    "reported": 29,
    "randomised": null,
    "analysed": 27
  },
  "outcomes": [
    {
      "construct": "User-rated app quality",
      "instrument": "Spanish User Version of the Mobile Application Rating Scale (uMARS)",
      "follow_up": "After use during the 24-week intervention",
      "denominator": 27,
      "reported_result": "Overall app-quality mean 4.33/5 (SD 0.36); subjective quality 3.94 (SD 0.61), Table 2. These are user ratings, not independent knowledge, behaviour or clinical efficacy measures."
    }
  ],
  "appraisal": {
    "allocation": "Intervention-arm respondents; two of 29 did not complete the intervention.",
    "measurement": "Self-reported uMARS; the instrument’s labelled objective domains are still user ratings.",
    "missing_data": "27 analysed from 29 described here; the later outcome report describes 30 allocated to intervention. Exact person-level overlap is not reconstructed.",
    "selective_reporting": "No significant demographic subgroup associations do not establish equivalent usability across populations.",
    "conflicts": "Public Spanish research funding; authors declare no conflicts. Same research group developed and evaluated the programme.",
    "limitations": "Small single-region responder sample, no complementary qualitative interviews or control group. NCT06048757 linkage prevents treating this as an independent trial."
  },
  "extraction_status": "Targeted original full-text methods, Tables 1–4 and limitations appraisal.",
  "support_depth": "Original PDF pp. 3–7, Table 2 p. 5 visually inspected; matching full XML verified locally.",
  "appraised_on": "2026-10-16",
  "related_reports": [
    {
      "relationship": "Usability report within the same registered trial as the 2026 secondary analysis; not an additional independent sample",
      "url": "https://clinicaltrials.gov/api/v2/studies/NCT06048757"
    }
  ]
}
```

### diactive-1-body-composition-2026

```json
{
  "id": "diactive-1-body-composition-2026",
  "game_id": "diactive-1",
  "report_citation": "Muñoz-Pardeza et al. (2026), Effects of Diactive-1–Supported Progressive Resistance Training on Body Composition in Youth With Type 1 Diabetes",
  "report_urls": [
    "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13140196/fullTextXML",
    "https://clinicaltrials.gov/api/v2/studies/NCT06048757"
  ],
  "intervention_version": "Diactive-1 programme in NCT06048757, October 2023–September 2024; distinct from the later v2.0 scale-up trial.",
  "purpose": "Secondary analysis of anthropometry and DXA body composition",
  "design": "24-week parallel randomised trial: app-supported progressive resistance training plus initial educator instruction versus usual care/waiting list. This report is a secondary analysis of a trial powered for insulin dose.",
  "population": "62 Spanish-speaking children/adolescents aged 8–18 with T1D for more than six months, recruited through one Spanish hospital; smartphone/internet access required.",
  "sample": {
    "reported": 62,
    "randomised": 62,
    "analysed": "62 in intention-to-treat mixed models; 58 in per-protocol analysis"
  },
  "outcomes": [
    {
      "construct": "Lean mass",
      "instrument": "Dual-energy X-ray absorptiometry (DXA); intention-to-treat mixed model",
      "follow_up": "Baseline to week 24",
      "denominator": "30 intervention; 32 usual care",
      "reported_result": "Between-group difference in change 0.88 kg (95% CI 0.09–1.66), Table 2. Secondary outcome; no separate body-composition power calculation."
    },
    {
      "construct": "Bone mineral content",
      "instrument": "DXA; intention-to-treat mixed model",
      "follow_up": "Baseline to week 24",
      "denominator": "30 intervention; 32 usual care",
      "reported_result": "Between-group difference in change 33.55 g (95% CI 7.39–59.71), Table 2. Clinical implications and persistence after intervention remain uncertain."
    },
    {
      "construct": "Fat mass and global areal bone mineral density",
      "instrument": "DXA; intention-to-treat mixed models",
      "follow_up": "Baseline to week 24",
      "denominator": "30 intervention; 32 usual care",
      "reported_result": "Table 2: fat mass difference 0.39 kg (95% CI −0.49–1.28); global areal bone mineral density difference 0.00 g/cm² (95% CI −0.01–0.01). No significant between-group anthropometric/fat-mass difference reported. Regional findings differ and cannot support a blanket bone-health improvement claim."
    }
  ],
  "appraisal": {
    "allocation": "Block allocation by principal investigator; data collectors and analysts described as blinded, participants unblinded. No independent concealment reconstruction.",
    "measurement": "DXA outcomes; main Table 2 header/rows inspected in original JATS. Regional figures/supplement tables and sarcopenia risk estimates are not fully verified in this extraction.",
    "missing_data": "Three intervention and one control withdrawal; 4.2% data loss reported. Mixed models used available observations without imputation; missingness assumptions remain consequential.",
    "selective_reporting": "Secondary outcomes with multiple regional analyses; original trial powered for total daily insulin dose. No universal improvement or safety conclusion.",
    "conflicts": "Public Spanish/EU funding; authors declare no conflicts. Same group developed/evaluated programme.",
    "limitations": "Small single-region sample, unblinded activity, baseline disease-duration imbalance, heterogeneous training exposure and no post-intervention persistence assessment. Original JATS sex-count cells are internally inconsistent; no demographic percentage is inferred from them."
  },
  "extraction_status": "Full original XML methods/main results/limitations and Table 2 inspected; PDF routes blocked; supplementary tables not fully appraised.",
  "support_depth": "Original JATS Methods (Interventions/Statistical Analysis), Results (Study Participants/Intervention Effect), Table jcsm70257-tbl-0002 with original row/column structure, Strengths and Limitations. PDF page-image confirmation remains unavailable; no graph values or secondary sarcopenia estimates extracted.",
  "appraised_on": "2026-10-16",
  "related_reports": [
    {
      "relationship": "Protocol for NCT06048757; not an independent outcome study",
      "url": "https://www.frontiersin.org/journals/endocrinology/articles/10.3389/fendo.2024.1354734/full"
    },
    {
      "relationship": "2025 primary metabolic/strength report of same NCT06048757; bibliographic identity linked, full-text outcome appraisal remains unresolved",
      "url": "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:40802196&format=json"
    },
    {
      "relationship": "Distinct later v2.0 scale-up trial NCT07290868, active-not-recruiting with no posted results at check; do not combine samples",
      "url": "https://clinicaltrials.gov/api/v2/studies/NCT07290868"
    }
  ]
}
```

### bant-rct-2017

```json
{
  "id": "bant-rct-2017",
  "game_id": "bant",
  "report_citation": "Goyal et al. (2017), A Mobile App for the Self-Management of Type 1 Diabetes Among Adolescents: A Randomized Controlled Trial",
  "report_urls": [
    "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5495971/fullTextXML",
    "https://clinicaltrials.gov/api/v2/studies/NCT01899274"
  ],
  "intervention_version": "Updated RCT version supplied on iPhone 4S with OneTouch UltraMini and investigational BluGlu adapter, 2013–2016; not the earlier pilot or bant II for T2D.",
  "purpose": "Clinical and self-management effects of continuing gamified monitoring support",
  "design": "12-month open-label parallel randomised trial; usual clinical care plus bant versus usual care alone. NCT01899274.",
  "population": "92 English-speaking adolescents aged 11–16, T1D at least one year and repeated HbA1c 8.0–10.5%, recruited in two Toronto paediatric centres.",
  "sample": {
    "reported": 92,
    "randomised": 92,
    "analysed": "Figure 2: 46 intervention and 45 control; endpoint data vary"
  },
  "outcomes": [
    {
      "construct": "Glycaemic control",
      "instrument": "Clinical HbA1c; longitudinal mixed model",
      "follow_up": "Baseline through 12 months",
      "denominator": "46 intervention/45 control in Figure 2; time-specific availability varies",
      "reported_result": "No significant between-group HbA1c difference over the trial (P=.99). At 12 months mean HbA1c was 8.96% in both arms (SD 1.3 intervention, 1.2 control). This does not establish equivalence."
    },
    {
      "construct": "Mild hypoglycaemic events",
      "instrument": "Downloaded meter/pump readings below 3.4 mmol/L, with contemporaneous readings grouped",
      "follow_up": "50 days before visits; baseline and 12-month values shown",
      "denominator": "Endpoint-specific denominator not supplied in Table 3",
      "reported_result": "Table 3 reports means 10.00 to 11.52 in intervention and 8.49 to 7.54 in control, with between-group P=.047. This is not a favourable secondary finding; no effect confidence interval is supplied. The article’s statement of no secondary improvements must not become “all secondary outcomes were null”. Numerous secondary tests, the skewed event distribution and absent endpoint denominators/interval estimates limit interpretation; this does not by itself establish causal harm."
    },
    {
      "construct": "Exploratory subgroup glycaemic control",
      "instrument": "HbA1c in participants selected by at least five daily glucose checks at 12 months",
      "follow_up": "12 months",
      "denominator": "8 intervention; 5 control",
      "reported_result": "An exploratory post-randomisation subgroup showed a 0.58-percentage-point within-intervention HbA1c decrease. Selection by subsequent monitoring behaviour and small numbers preclude interpreting this as the randomised treatment effect."
    },
    {
      "construct": "Use and satisfaction",
      "instrument": "Wireless reading-upload categories; satisfaction questionnaire",
      "follow_up": "12 months",
      "denominator": "46 usage records; 45 satisfaction responses",
      "reported_result": "Table 4 classifies 12 users as moderate and four as high engagement; only the high category is at least three upload days per week. At 12 months 34/45 were satisfied/very satisfied. The abstract’s ≥3-days shorthand for moderate+high is not adopted."
    }
  ],
  "appraisal": {
    "allocation": "Random blocks stratified by site and insulin regimen; participants, delivery and clinical outcomes unblinded.",
    "measurement": "HbA1c clinical assays; secondary measures combine logs and self-report. Numerous secondary/exploratory tests; mild-event row retained.",
    "missing_data": "One control withdrawal and three intervention discontinuations in flow; mixed models retain available observations. Do not treat 91 as complete data for every endpoint.",
    "selective_reporting": "Prespecified primary result separated from exploratory ≥5-checks/day subgroup; no substitution of favourable subgroup for null overall contrast.",
    "conflicts": "Hospital for Sick Children and University Health Network jointly own IP; named authors eligible to benefit commercially, disclosed by article.",
    "limitations": "Trial hardware and extra-phone burden limit applicability to later consumer versions. Component effects of rewards, trends and social features not isolated. Repeated follow-up under use is not post-withdrawal learning retention."
  },
  "extraction_status": "Original trial methods, feature table, results, discussion and disclosures appraised; linked registry identity verified.",
  "support_depth": "Original PDF pp. 3–9, 11–14; Figure 2 p. 7 and Tables 1/3/4 pp. 3/8/11 visually checked. Matched full XML available.",
  "appraised_on": "2026-10-16"
}
```

## Current physiology corrections

### Correction 1

A descriptive analysis of two sensor-augmented pump trials assessed basal insulin requirements in 33 participants. Using a rise exceeding 20% for at least 90 minutes, 17/33 (52%) met the definition. Among affected participants, the increase in insulin requirement was 58.1% (IQR 28.8–110.6%) in the derivation set and 65.5% (IQR 45.6–87.4%) in the confirmation set. These IQRs describe magnitude among cases, not prevalence ([Ostrovski et al., 2020; online 2019](https://pubmed.ncbi.nlm.nih.gov/31630987/), indexed abstract). In a separate 114-person T1D study, Perriello and colleagues used intravenous insulin delivered by a Harvard pump; 101/114 met their specified requirement-rise criterion. Population, delivery route, fasting protocol and definition differ, so these frequencies are not interchangeable prevalence estimates ([Perriello et al., 1991](https://pubmed.ncbi.nlm.nih.gov/2055337/), Methods and Results, pp. 22–23).

### Correction 2

Cortisol and growth hormone have different temporal profiles; their relative contributions to a dawn response require study-specific evidence.

### Correction 3

Growth-hormone secretion is pulsatile and linked to sleep, but a fixed peak concentration or lag cannot be assigned to every dawn response. In seven participants with T1D, suppressing nocturnal GH spikes with somatostatin while replacing basal glucagon and GH left no statistically detectable early-night versus dawn difference in hepatic glucose production; replacing the nocturnal GH spikes restored a higher dawn value ([Perriello et al., 1990](https://pubmed.ncbi.nlm.nih.gov/2406181/), Methods and Results, pp. 53–56, Figure 5). This perturbation supports a GH contribution under the protocol. It does not quantify cortisol's independent contribution, establish that the pathways are non-redundant, or identify a universal intracellular signalling mechanism.

### Correction 4

In 26 adolescents with T1D, the dawn increase in insulin requirement correlated with overnight GH; a seven-person suppression substudy also supported a GH contribution ([Edge et al., 1990](https://pubmed.ncbi.nlm.nih.gov/2096008/), indexed abstract). Separately, Perriello's 114-person study reported an inverse unadjusted correlation of dawn magnitude with diabetes duration (r = −0.72, P < 0.001), and a weaker correlation with age (r = −0.28, P < 0.05). In the 84-person subset with comparable glycated-haemoglobin measurements, age did not contribute significantly to a multivariable model including diabetes duration and glycated haemoglobin ([Perriello et al., 1991](https://pubmed.ncbi.nlm.nih.gov/2055337/), Results, pp. 24–25). The unadjusted association and adjusted model answer different questions; neither establishes an age-driven change in dawn physiology.

### Correction 5

Dawn-related hepatic glucose production and whole-body insulin requirements are distinct endpoints. The 1990 Perriello clamp experiment measured glucose fluxes and found reduced hepatic and peripheral insulin sensitivity at dawn. In the 1991 overnight titration study, intravenous insulin requirements increased from 0.102 to 0.135 mU·kg⁻¹·min⁻¹ between the reported nadir at 02:40 and peak at 06:40. The infusion requirement is not a direct measure of hepatic glucose output, and this peak-to-nadir contrast is not the study's separate average-window measure of dawn magnitude ([Perriello et al., 1990](https://pubmed.ncbi.nlm.nih.gov/2406181/); [1991](https://pubmed.ncbi.nlm.nih.gov/2055337/), original Methods and Results). Glycogenolysis, gluconeogenesis, peripheral disposal and insulin exposure may all contribute to the resulting glucose trajectory; these measurements do not partition their contributions across treatment modalities.

### Correction 6

Three issues remain unsettled. (i) The GH suppression/replacement experiment supports a GH contribution under its controlled protocol, but does not partition independent cortisol and GH effects or establish a universal hormonal hierarchy ([Perriello et al., 1990](https://pubmed.ncbi.nlm.nih.gov/2406181/)). (ii) Diurnal duration. Whether a true "dusk phenomenon" — a smaller pre-dinner rise in hepatic insulin demand — exists as a separate physiological entity is contested; the §14 evidence on diurnal ISF variation suggests it is more likely a continuum of circadian insulin-sensitivity variation than a discrete dawn-mirroring event. (iii) Reproducibility depends on the setting. Perriello and colleagues found similar overnight insulin-requirement profiles in 29 participants studied on three nights under a standardised fasting/infusion protocol ([Perriello et al., 1991](https://pubmed.ncbi.nlm.nih.gov/2055337/), Methods and Results, pp. 22–24, Figures 4–6). This does not establish reproducibility during usual daily living, where insulin delivery, sleep, activity and food intake vary, or identify a fixed number of monitoring nights sufficient for clinical decisions.

### Correction 7

Diabetes distress describes the emotional burden of living with diabetes and its management demands. Instruments must be distinguished: the general 17-item Diabetes Distress Scale (DDS-17) has emotional-burden, physician-related, regimen-related and interpersonal subscales ([Polonsky et al., 2005](https://pubmed.ncbi.nlm.nih.gov/15735199/)). The longitudinal study of [Fisher et al. (2016)](https://pubmed.ncbi.nlm.nih.gov/27118163/) used the **28-item T1-Diabetes Distress Scale (T1-DDS)**: 305 adults completed the baseline survey and 224 completed the nine-month follow-up. Table 2 reports 42.1% baseline prevalence at the study-specific threshold of ≥2.0, but provides no category counts from which to reconstruct that percentage. For change in either direction, the Results report 52 of the 224 follow-up participants crossing the threshold (23.2%, calculated as 52/224). Among those initially below the threshold, 19% crossed above it; among those initially above, 29% crossed below. These are different conditional denominators, not two population prevalence estimates (Methods and Results, pp. 1124–1126, Table 2). Follow-up loss and recruitment from four California clinics limit a population-wide prevalence interpretation. Distress is also distinct from clinical depression: the overlap proportions reported by [Fisher, Gonzalez and Polonsky (2014)](https://pubmed.ncbi.nlm.nih.gov/24606397/) came from a separate T2D cohort and must not be used as T1D prevalence estimates.

### Correction 8

The DCCT randomised 1,441 people with T1D to intensive or conventional treatment and followed them for a mean of 6.5 years. The analysed retinal endpoint was a change of at least three steps on the photographic retinopathy scale, sustained for at least six months. In the 726-person cohort without baseline retinopathy, intensive treatment reduced the adjusted mean risk of developing this endpoint by 76% (95% CI 62–85); in the 715-person cohort with mild baseline retinopathy, it reduced progression by 54% (95% CI 39–66). Severe hypoglycaemia increased two- to threefold under the trial's historical regimens. These are treatment-group comparisons for specified populations and outcomes, not effects per one-percentage-point HbA1c reduction ([DCCT Research Group, 1993](https://pubmed.ncbi.nlm.nih.gov/8366922/), original Methods and Results, pp. 978–982, Table 2).

### Correction 9

> - DCCT Research Group. (1993). "The effect of intensive treatment of diabetes on the development and progression of long-term complications in insulin-dependent diabetes mellitus." *N Engl J Med*, 329(14):977-986. [PubMed](https://pubmed.ncbi.nlm.nih.gov/8366922/) — Retinopathy endpoint, treatment contrast and safety context checked in the original Methods and Results, using the annotated reprint retained in the 1994 DCCT analysis documentation.

