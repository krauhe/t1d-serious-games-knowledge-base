# Targeted scientific revision: glucose–insulin models

Date: 22 September 2026. Source version: `BG-SCIENCE.md`, `2026-09-22-v1`.

## Changes

1. Canonical sections 28–29 were revised in the T1D Simulator repository and imported through the existing physiology hook. No generated chapter was edited by hand and no simulator calculations were changed.
2. Section 28 now covers representation, identifiability, experimental protocols, fit versus prediction, virtual cohorts and controller evaluation. Section 29 contains one comparison table and seven model profiles with a consistent purpose/structure, evidence/interpretation and scope/access sequence.
3. Corrections include Hovorka's glucose-exchange constant, the interpretation of Michaelis–Menten utilization, Cambridge population/variability assumptions, and UVA/Padova release history and virtual-subject generation. The comparison separates clinical participants, prediction pairs and numerical runs.
4. Al Ahdab et al. (2021) is included as a T2D comparator, with glucose-only meal inputs, retained endogenous secretion, combined medication/activity/stress scope and an explicit integrated-model validation gap.
5. The short model-family page now links to the canonical comparison and retains only game-specific appraisal recommendations. It no longer duplicates a model catalogue or implies that physiological complexity establishes educational benefit.

## Evidence coverage

The [source register](2026-09-22_model-source-register.json) records ten supporting publications and actual reading boundaries. Seven full texts are retained in the canonical physiology collection: two reused and five newly acquired. Three local acquisition gaps remain: Bergman (1979), Wilinska (2010) and Dalla Man (2014). The latter two were read online in full-text form but local retrieval returned challenges/errors. Sorensen's scanned title and abstract were inspected; its detailed comparative discussion relies on Pompa's later reconstruction.

This is targeted appraisal, not a comprehensive search of all 2026 models. The historic serious-game search cut-off and all game-availability dates are unchanged. The source register distinguishes local link reachability, document identity and claim-reading depth. Download failure is not evidence of a paywall or a false scientific claim.

## Verification

1. Physiology synchronization passed: 30 complete imported chapters, with integrity, idempotence, overwrite protection and offline-snapshot tests.
2. Private site and standalone tablet builds passed: 56 reading chapters, approximately 9.88 MiB for the standalone file.
3. Existing validation passed: 46 games, 23 study/report records, 59 rendered HTML pages, 55 navigable source pages and 12 private review images.
4. Existing PDF-export structural tests passed: print lifecycle, fallback, contents, anchors and public/private-image separation. No new PDF or browser print-layout validation was performed.
5. Visual browser inspection was attempted but the browser security policy blocked the local file URL. No alternative route was used to circumvent that restriction; visual inspection remains outstanding.

**Revision status:** the in-scope scientific and duplication corrections are fixed locally; three source-retention gaps and visual browser inspection remain open. Other chapters retain their earlier scientific appraisal limits. Nothing was pushed or published.
